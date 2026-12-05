// OLTP load generator for SPARQL endpoints: many small concurrent reads and writes, as an
// editing application on top of a triple store sends them. Standard library only.
//
//	oltp gen  -assets 200000 -docs 10000 [-schema] -out data.nq
//	oltp run  -engine tripletrail -query URL -update URL -gsp URL -workloads point,edit
//	          -clients 1,4,16,64 -duration 10s -warmup 2s [-think 1s -pool 0 -inference rdfs] -out results.json
//
// Each client is a closed loop (send, wait for the answer, send the next), on its own
// keep-alive connection unless -pool caps them. With -think, each client is a user who waits
// a random think time (exponential, that mean) before each request. Latency is wall-clock at
// the client, HTTP included. With -inference, the answers of the workloads that need
// entailment are checked against the row counts that level implies.
package main

import (
	"bufio"
	"bytes"
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"math/rand"
	"net/http"
	"net/url"
	"os"
	"sort"
	"strconv"
	"strings"
	"sync"
	"sync/atomic"
	"time"
)

const (
	ns    = "http://example.org/oltp/"
	teams = 16
	agent = "urn:sparql-guard:user:team"
	xsd   = "http://www.w3.org/2001/XMLSchema#"
	geo   = "http://www.opengis.net/ont/geosparql#"
)

func asset(i int) string   { return fmt.Sprintf("<%sasset/%d>", ns, i) }
func doc(i int) string     { return fmt.Sprintf("<%sdoc/%d>", ns, i) }
func p(name string) string { return "<" + ns + name + ">" }

var classes = []string{"Signal", "Switch", "Balise", "Sign"}

func status(i int) string {
	switch i % 20 {
	case 0:
		return "retired"
	case 1:
		return "planned"
	}
	return "active"
}

func gen(args []string) {
	fs := flag.NewFlagSet("gen", flag.ExitOnError)
	n := fs.Int("assets", 200000, "assets (about 11 triples each)")
	docs := fs.Int("docs", 10000, "named graphs of 10 triples each")
	out := fs.String("out", "oltp.nq", "N-Quads output")
	schema := fs.Bool("schema", false, "add an RDFS / OWL 2 RL schema and the part-of tree (the users suite)")
	fs.Parse(args)
	f, err := os.Create(*out)
	if err != nil {
		panic(err)
	}
	w := bufio.NewWriterSize(f, 1<<20)
	rng := rand.New(rand.NewSource(42))
	for i := 0; i < *n; i++ {
		a := asset(i)
		g := fmt.Sprintf("<%sgeom/%d>", ns, i)
		km := fmt.Sprintf("%.3f", rng.Float64()*500)
		fmt.Fprintf(w, "%s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> %s .\n", a, p(classes[i%len(classes)]))
		fmt.Fprintf(w, "%s %s \"Asset %d\" .\n", a, p("label"), i)
		fmt.Fprintf(w, "%s %s \"%s\" .\n", a, p("status"), status(i))
		fmt.Fprintf(w, "%s %s <%s%d> .\n", a, p("owner"), agent, i%teams)
		fmt.Fprintf(w, "%s %s \"%s\"^^<%sdecimal> .\n", a, p("km"), km, xsd)
		fmt.Fprintf(w, "%s %s %s .\n", a, p("next"), asset((i+1)%*n))
		fmt.Fprintf(w, "%s %s \"2026-01-01T00:00:00Z\"^^<%sdateTime> .\n", a, p("modified"), xsd)
		fmt.Fprintf(w, "%s %s \"1\"^^<%sinteger> .\n", a, p("version"), xsd)
		fmt.Fprintf(w, "%s <%shasGeometry> %s .\n", a, geo, g)
		fmt.Fprintf(w, "%s <%sasWKT> \"POINT(%.6f %.6f)\"^^<%swktLiteral> .\n", g, geo, 5+rng.Float64()*25, 58+rng.Float64()*12, geo)
	}
	if *schema {
		writeSchema(w, *n)
	}
	for j := 0; j < *docs; j++ {
		for k := 0; k < 10; k++ {
			fmt.Fprintf(w, "%s %s \"note %d of document %d\" %s .\n", doc(j), p(fmt.Sprintf("field%d", k)), k, j, doc(j))
		}
	}
	w.Flush()
	f.Close()
}

// The schema of the users suite: a class tree, a sub property, an inverse and a transitive
// property, and the part-of tree they act on (asset -> section of 100 -> line of 20 sections ->
// the network). The answers of the inference workloads follow from it (expected below).
func writeSchema(w io.Writer, n int) {
	const sub, spo = "<http://www.w3.org/2000/01/rdf-schema#subClassOf>", "<http://www.w3.org/2000/01/rdf-schema#subPropertyOf>"
	const owl = "http://www.w3.org/2002/07/owl#"
	for _, t := range [][2]string{{"Signal", "SignallingAsset"}, {"Balise", "SignallingAsset"},
		{"Switch", "TrackAsset"}, {"SignallingAsset", "Asset"}, {"TrackAsset", "Asset"}, {"Sign", "Asset"}} {
		fmt.Fprintf(w, "%s %s %s .\n", p(t[0]), sub, p(t[1]))
	}
	fmt.Fprintf(w, "%s %s %s .\n", p("owner"), spo, p("responsible"))
	fmt.Fprintf(w, "%s <%sinverseOf> %s .\n", p("next"), owl, p("previous"))
	fmt.Fprintf(w, "%s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <%sTransitiveProperty> .\n", p("partOf"), owl)
	for i := 0; i < n; i++ {
		fmt.Fprintf(w, "%s %s <%ssection/%d> .\n", asset(i), p("partOf"), ns, i/100)
	}
	for s := 0; s <= (n-1)/100; s++ {
		fmt.Fprintf(w, "<%ssection/%d> %s <%sline/%d> .\n", ns, s, p("partOf"), ns, s/20)
	}
	for l := 0; l <= (n-1)/2000; l++ {
		fmt.Fprintf(w, "<%sline/%d> %s <%snetwork> .\n", ns, l, p("partOf"), ns)
	}
}

// expected is the number of rows an inference workload answers at each level (none, rdfs,
// owl-rl); a workload not listed is not checked.
var expected = map[string]map[string]int{
	"typed":   {"none": 0, "rdfs": 1, "owl-rl": 1},   // asset by label, typed Asset (subClassOf)
	"class":   {"none": 0, "rdfs": 10, "owl-rl": 10}, // Assets a team is responsible for (subClassOf, subPropertyOf)
	"inverse": {"none": 0, "rdfs": 0, "owl-rl": 1},   // previous asset (inverseOf)
	"partof":  {"none": 1, "rdfs": 1, "owl-rl": 3},   // section, line, network (TransitiveProperty)
}

// ---- requests

type kind int

const (
	query kind = iota
	update
	gspPut
)

type request struct {
	op   string
	kind kind
	body string
	gsp  string // graph IRI for gspPut
}

type client struct {
	id     int
	rng    *rand.Rand
	seq    int
	assets int
	docs   int
}

// pick an asset the client's team owns and may see (not retired).
func (c *client) ownAsset() int {
	team := c.id % teams
	for {
		i := c.rng.Intn(c.assets/teams)*teams + team
		if i < c.assets && status(i) != "retired" {
			return i
		}
	}
}

func (c *client) anyAsset() int { return c.ownAsset() } // visible to every rule set we test

func (c *client) make(op string) request {
	switch op {
	case "point":
		return request{op, query, fmt.Sprintf("SELECT ?p ?o WHERE { %s ?p ?o }", asset(c.anyAsset())), ""}
	case "lookup":
		return request{op, query, fmt.Sprintf("SELECT ?a ?km WHERE { ?a %s \"Asset %d\" ; %s ?km }", p("label"), c.anyAsset(), p("km")), ""}
	case "hop":
		return request{op, query, fmt.Sprintf("SELECT ?n ?l ?s WHERE { %s %s ?n . ?n %s ?l ; %s ?s }", asset(c.anyAsset()), p("next"), p("label"), p("status")), ""}
	case "insert":
		c.seq++
		s := fmt.Sprintf("<%snew/%d-%d-%d>", ns, c.id, c.seq, time.Now().UnixNano())
		return request{op, update, fmt.Sprintf(
			"INSERT DATA { %s a %s ; %s \"New %d\" ; %s \"planned\" ; %s <%s%d> ; %s \"1.5\"^^<%sdecimal> ; %s 1 }",
			s, p("Signal"), p("label"), c.seq, p("status"), p("owner"), agent, c.id%teams, p("km"), xsd, p("version")), ""}
	case "edit":
		a := asset(c.ownAsset())
		return request{op, update, fmt.Sprintf(
			"DELETE { %[1]s %[2]s ?m ; %[3]s ?v } INSERT { %[1]s %[2]s ?now ; %[3]s ?v2 } WHERE { %[1]s %[2]s ?m ; %[3]s ?v . BIND(NOW() AS ?now) BIND(?v + 1 AS ?v2) }",
			a, p("modified"), p("version")), ""}
	case "typed":
		return request{op, query, fmt.Sprintf("SELECT ?a ?km WHERE { ?a %s \"Asset %d\" ; a %s ; %s ?km }", p("label"), c.anyAsset(), p("Asset"), p("km")), ""}
	case "class":
		return request{op, query, fmt.Sprintf("SELECT ?a WHERE { ?a a %s ; %s <%s%d> } LIMIT 10", p("Asset"), p("responsible"), agent, c.id%teams), ""}
	case "inverse":
		return request{op, query, fmt.Sprintf("SELECT ?b WHERE { %s %s ?b }", asset(c.anyAsset()), p("previous")), ""}
	case "partof":
		return request{op, query, fmt.Sprintf("SELECT ?x WHERE { %s %s ?x }", asset(c.anyAsset()), p("partOf")), ""}
	case "gsp":
		j := c.rng.Intn(c.docs)
		var b strings.Builder
		for k := 0; k < 10; k++ {
			fmt.Fprintf(&b, "%s %s \"edit %d of document %d\" .\n", doc(j), p(fmt.Sprintf("field%d", k)), c.rng.Intn(1000000), j)
		}
		return request{op, gspPut, b.String(), strings.Trim(doc(j), "<>")}
	}
	panic("unknown op " + op)
}

var mixes = map[string][]struct {
	op string
	w  int
}{
	"read90": {{"point", 30}, {"lookup", 30}, {"hop", 30}, {"edit", 10}},
	"rw50":   {{"point", 25}, {"hop", 25}, {"edit", 25}, {"insert", 25}},
	// The users suite: what many people browsing an asset register send, half of it needing
	// entailment; users also writes (3% edits, 2% inserts).
	"users-ro": {{"point", 30}, {"lookup", 15}, {"hop", 15}, {"typed", 20}, {"class", 5}, {"inverse", 5}, {"partof", 10}},
	"users":    {{"point", 30}, {"lookup", 15}, {"hop", 15}, {"typed", 15}, {"class", 5}, {"inverse", 5}, {"partof", 10}, {"edit", 3}, {"insert", 2}},
}

func (c *client) next(workload string) request {
	if m, ok := mixes[workload]; ok {
		r := c.rng.Intn(100)
		for _, e := range m {
			if r < e.w {
				return c.make(e.op)
			}
			r -= e.w
		}
	}
	return c.make(workload)
}

// ---- running

type endpoints struct {
	query, update, gsp string
	headers            map[string]string // per client: %d replaced by the team
	form               bool
}

// send sends r and returns the status and, when count is set, the rows of the SPARQL JSON
// answer (-1 when not counted or not readable).
func send(h *http.Client, ep *endpoints, c *client, r request, count bool) (int, int, error) {
	var req *http.Request
	var err error
	switch r.kind {
	case query:
		req, err = http.NewRequest("POST", ep.query, strings.NewReader(r.body))
		req.Header.Set("Content-Type", "application/sparql-query")
		req.Header.Set("Accept", "application/sparql-results+json")
	case update:
		if ep.form {
			req, err = http.NewRequest("POST", ep.update, strings.NewReader("update="+url.QueryEscape(r.body)))
			req.Header.Set("Content-Type", "application/x-www-form-urlencoded")
		} else {
			req, err = http.NewRequest("POST", ep.update, strings.NewReader(r.body))
			req.Header.Set("Content-Type", "application/sparql-update")
		}
	case gspPut:
		req, err = http.NewRequest("PUT", ep.gsp+"?graph="+url.QueryEscape(r.gsp), strings.NewReader(r.body))
		req.Header.Set("Content-Type", "application/n-triples")
	}
	if err != nil {
		return 0, -1, err
	}
	for k, v := range ep.headers {
		req.Header.Set(k, strings.ReplaceAll(v, "%d", strconv.Itoa(c.id%teams)))
	}
	resp, err := h.Do(req)
	if err != nil {
		return 0, -1, err
	}
	defer resp.Body.Close()
	if !count {
		io.Copy(io.Discard, resp.Body)
		return resp.StatusCode, -1, nil
	}
	var ans struct {
		Results struct {
			Bindings []json.RawMessage `json:"bindings"`
		} `json:"results"`
	}
	if json.NewDecoder(resp.Body).Decode(&ans) != nil {
		io.Copy(io.Discard, resp.Body)
		return resp.StatusCode, -1, nil
	}
	return resp.StatusCode, len(ans.Results.Bindings), nil
}

type opStats struct {
	N    int     `json:"n"`
	P50  float64 `json:"p50_ms"`
	P90  float64 `json:"p90_ms"`
	P95  float64 `json:"p95_ms"`
	P99  float64 `json:"p99_ms"`
	Max  float64 `json:"max_ms"`
	Mean float64 `json:"mean_ms"`
	Errs int     `json:"errors"`
	// Answers with another row count than the inference level implies (expected).
	Wrong int `json:"wrong,omitempty"`
}

type result struct {
	Engine    string              `json:"engine"`
	Scenario  string              `json:"scenario"`
	Inference string              `json:"inference,omitempty"` // none | rdfs | owl-rl; answers checked when set
	ThinkMs   int64               `json:"think_ms,omitempty"`  // mean think time of a user; 0: closed loop
	Pool      int                 `json:"pool,omitempty"`      // connections shared by the clients; 0: one each
	Workload  string              `json:"workload"`
	Clients   int                 `json:"clients"`
	Seconds   float64             `json:"seconds"`
	OpsPerS   float64             `json:"ops_per_s"`
	All       opStats             `json:"all"`
	Ops       map[string]*opStats `json:"ops"`
	FirstErr  string              `json:"first_error,omitempty"`
	FirstBad  string              `json:"first_wrong,omitempty"`
}

func stats(lat []float64, errs int) *opStats {
	s := &opStats{N: len(lat), Errs: errs}
	if len(lat) == 0 {
		return s
	}
	sort.Float64s(lat)
	q := func(f float64) float64 { return lat[int(f*float64(len(lat)-1))] }
	sum := 0.0
	for _, v := range lat {
		sum += v
	}
	s.P50, s.P90, s.P95, s.P99, s.Max, s.Mean = q(0.5), q(0.9), q(0.95), q(0.99), lat[len(lat)-1], sum/float64(len(lat))
	return s
}

func runOne(ep *endpoints, workload string, nclients int, warmup, dur, think time.Duration, pool int, level string, assets, docs int, seed int64) result {
	// One keep-alive connection per client, or pool connections shared by all of them.
	idle := nclients
	if pool > 0 {
		idle = pool
	}
	tr := &http.Transport{MaxIdleConnsPerHost: idle, MaxConnsPerHost: pool, DisableCompression: true}
	h := &http.Client{Transport: tr, Timeout: 120 * time.Second}
	defer tr.CloseIdleConnections()
	type sample struct {
		op    string
		ms    float64
		err   bool
		wrong bool
	}
	var measuring atomic.Bool
	var stop atomic.Bool
	var firstErr, firstBad atomic.Value
	per := make([][]sample, nclients)
	var wg sync.WaitGroup
	for k := 0; k < nclients; k++ {
		wg.Add(1)
		go func(k int) {
			defer wg.Done()
			c := &client{id: k, rng: rand.New(rand.NewSource(seed*1000 + int64(k))), assets: assets, docs: docs}
			if think > 0 {
				// Users arrive spread over one think time, not all at once.
				time.Sleep(time.Duration(c.rng.Float64() * float64(think)))
			}
			for !stop.Load() {
				r := c.next(workload)
				want, check := expected[r.op][level]
				t := time.Now()
				code, rows, err := send(h, ep, c, r, check)
				ms := float64(time.Since(t).Microseconds()) / 1000
				bad := err != nil || code >= 300
				if bad && firstErr.Load() == nil {
					firstErr.Store(fmt.Sprintf("%s: %d %v", r.op, code, err))
				}
				wrong := !bad && check && rows != want
				if wrong && firstBad.Load() == nil {
					firstBad.Store(fmt.Sprintf("%s: %d rows, %d expected at %s: %s", r.op, rows, want, level, r.body))
				}
				if measuring.Load() {
					per[k] = append(per[k], sample{r.op, ms, bad, wrong})
				}
				if think > 0 {
					d := time.Duration(c.rng.ExpFloat64() * float64(think))
					for d > 0 && !stop.Load() { // wake up for the end of the run
						s := min(d, 200*time.Millisecond)
						time.Sleep(s)
						d -= s
					}
				}
			}
		}(k)
	}
	time.Sleep(warmup)
	measuring.Store(true)
	t0 := time.Now()
	time.Sleep(dur)
	measuring.Store(false)
	el := time.Since(t0).Seconds()
	stop.Store(true)
	wg.Wait()
	all := []float64{}
	byOp := map[string][]float64{}
	errsOp, wrongOp := map[string]int{}, map[string]int{}
	errs, wrong := 0, 0
	for _, ss := range per {
		for _, s := range ss {
			if s.err {
				errs++
				errsOp[s.op]++
				continue
			}
			if s.wrong {
				wrong++
				wrongOp[s.op]++
			}
			all = append(all, s.ms)
			byOp[s.op] = append(byOp[s.op], s.ms)
		}
	}
	res := result{Workload: workload, Clients: nclients, Seconds: el, OpsPerS: float64(len(all)) / el,
		Ops: map[string]*opStats{}}
	res.All = *stats(all, errs)
	res.All.Wrong = wrong
	for op, l := range byOp {
		res.Ops[op] = stats(l, errsOp[op])
		res.Ops[op].Wrong = wrongOp[op]
	}
	for op, e := range errsOp {
		if _, ok := res.Ops[op]; !ok {
			res.Ops[op] = &opStats{Errs: e}
		}
	}
	if v := firstErr.Load(); v != nil {
		res.FirstErr = v.(string)
	}
	if v := firstBad.Load(); v != nil {
		res.FirstBad = v.(string)
	}
	return res
}

func run(args []string) {
	fs := flag.NewFlagSet("run", flag.ExitOnError)
	engine := fs.String("engine", "", "engine name (for the results)")
	scenario := fs.String("scenario", "open", "scenario name (for the results)")
	q := fs.String("query", "", "query endpoint")
	u := fs.String("update", "", "update endpoint")
	g := fs.String("gsp", "", "graph store endpoint")
	form := fs.Bool("form", false, "send updates as form posts")
	hdr := fs.String("header", "", "extra header Name: value; %d is replaced by the client's team (0..15)")
	wl := fs.String("workloads", "point,lookup,hop,insert,edit,gsp,read90,rw50", "workloads")
	cl := fs.String("clients", "1,2,4,8,16,32,64", "client counts")
	dur := fs.Duration("duration", 10*time.Second, "measured time per point")
	warm := fs.Duration("warmup", 2*time.Second, "unmeasured time before each point")
	assets := fs.Int("assets", 200000, "assets in the data")
	docs := fs.Int("docs", 10000, "documents in the data")
	out := fs.String("out", "", "append JSON lines here")
	think := fs.Duration("think", 0, "mean think time of a user before each request (exponential); 0: closed loop")
	pool := fs.Int("pool", 0, "connections the clients share; 0: one keep-alive connection each")
	level := fs.String("inference", "", "inference level the server runs (none, rdfs, owl-rl): checks the answers of typed, class, inverse and partof")
	fs.Parse(args)
	ep := &endpoints{query: *q, update: *u, gsp: *g, form: *form, headers: map[string]string{}}
	if *hdr != "" {
		k, v, _ := strings.Cut(*hdr, ":")
		ep.headers[strings.TrimSpace(k)] = strings.TrimSpace(v)
	}
	var w io.Writer = io.Discard
	if *out != "" {
		f, err := os.OpenFile(*out, os.O_CREATE|os.O_APPEND|os.O_WRONLY, 0o644)
		if err != nil {
			panic(err)
		}
		defer f.Close()
		w = f
	}
	seed := int64(1)
	for _, workload := range strings.Split(*wl, ",") {
		for _, cs := range strings.Split(*cl, ",") {
			n, _ := strconv.Atoi(cs)
			seed++
			r := runOne(ep, workload, n, *warm, *dur, *think, *pool, *level, *assets, *docs, seed)
			r.Engine, r.Scenario, r.Inference, r.ThinkMs, r.Pool = *engine, *scenario, *level, think.Milliseconds(), *pool
			line, _ := json.Marshal(r)
			w.Write(append(line, '\n'))
			fmt.Printf("%-9s %-8s %-6s %-8s c=%-5d %8.1f ops/s  p50 %7.2f  p95 %8.2f  p99 %8.2f ms  errors %d  wrong %d %s %s\n",
				*engine, *scenario, *level, workload, n, r.OpsPerS, r.All.P50, r.All.P95, r.All.P99, r.All.Errs, r.All.Wrong, r.FirstErr, r.FirstBad)
		}
	}
}

func main() {
	if len(os.Args) < 2 {
		fmt.Fprintln(os.Stderr, "usage: oltp gen|run [flags]")
		os.Exit(2)
	}
	_ = bytes.MinRead
	switch os.Args[1] {
	case "gen":
		gen(os.Args[2:])
	case "run":
		run(os.Args[2:])
	default:
		fmt.Fprintln(os.Stderr, "usage: oltp gen|run [flags]")
		os.Exit(2)
	}
}
