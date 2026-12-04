import java.io.FileOutputStream;
import java.io.OutputStream;
import java.nio.file.Path;

import org.eclipse.rdf4j.model.Model;
import org.eclipse.rdf4j.model.vocabulary.SHACL;
import org.eclipse.rdf4j.model.vocabulary.RDF4J;
import org.eclipse.rdf4j.repository.RepositoryException;
import org.eclipse.rdf4j.repository.sail.SailRepository;
import org.eclipse.rdf4j.repository.sail.SailRepositoryConnection;
import org.eclipse.rdf4j.sail.shacl.ShaclSail.TransactionSettings.ValidationApproach;
import org.eclipse.rdf4j.rio.RDFFormat;
import org.eclipse.rdf4j.rio.Rio;
import org.eclipse.rdf4j.sail.memory.MemoryStore;
import org.eclipse.rdf4j.sail.shacl.ShaclSail;
import org.eclipse.rdf4j.sail.shacl.ShaclSailValidationException;

/**
 * Validates a data file against a shapes file with RDF4J's ShaclSail on a memory store, the way
 * an application would: the shapes go into the shapes graph, then the data is added in one
 * transaction whose commit validates it (bulk validation).
 *
 * <pre>java -jar rdf4j-shacl-validate.jar &lt;data.nt or .ttl&gt; &lt;shapes.ttl&gt; &lt;report.ttl&gt;</pre>
 *
 * With {@code update <base.nt> <sample.nt> <shapes.ttl>}, it measures the cost of validating a
 * write instead: the shapes, then the base data without validation, then one validated
 * transaction that inserts the sample and one that deletes it (ShaclSail validates what a
 * transaction changes). A refused insert is rolled back and the sample added without validation,
 * so the delete has it to remove. Standard error gets "insert ..." and "delete ..." lines.
 *
 * Exits 0 when the data conforms, 1 when it does not (the report is written), 2 on an error.
 * Performance logging is on: standard error gets each shape's plan execution time.
 */
public class Validate {
  static RDFFormat format(String file) {
    return Rio.getParserFormatForFileName(file).orElse(RDFFormat.TURTLE);
  }

  public static void main(String[] args) throws Exception {
    if (args.length > 0 && args[0].equals("update")) {
      update(args[1], args[2], args[3]);
      return;
    }
    ShaclSail shacl = new ShaclSail(new MemoryStore());
    shacl.setDashDataShapes(true);
    shacl.setEclipseRdf4jShaclExtensions(true);
    // Logs each shape's plan execution time ("Execution of plan took N ms for:" and the shape),
    // which run_shacl.py sums per shape for the ten slowest.
    shacl.setPerformanceLogging(true);
    SailRepository repo = new SailRepository(shacl);
    long t0 = System.nanoTime();
    try (SailRepositoryConnection c = repo.getConnection()) {
      c.begin();
      c.add(Path.of(args[1]).toFile(), null, format(args[1]), RDF4J.SHACL_SHAPE_GRAPH);
      c.commit();
      System.err.printf("loaded the shapes in %.1f s%n", (System.nanoTime() - t0) / 1e9);
      long t1 = System.nanoTime();
      c.begin(ShaclSail.TransactionSettings.ValidationApproach.Bulk);
      c.add(Path.of(args[0]).toFile(), null, format(args[0]));
      try {
        c.commit();
        try (OutputStream out = new FileOutputStream(args[2])) {
          out.write(("@prefix sh: <http://www.w3.org/ns/shacl#> .\n"
              + "[] a sh:ValidationReport ; sh:conforms true .\n").getBytes());
        }
        System.err.printf("conforms in %.1f s%n", (System.nanoTime() - t1) / 1e9);
      } catch (RepositoryException e) {
        if (!(e.getCause() instanceof ShaclSailValidationException v)) {
          throw e;
        }
        Model report = v.validationReportAsModel();
        try (OutputStream out = new FileOutputStream(args[2])) {
          Rio.write(report, out, RDFFormat.TURTLE);
        }
        System.err.printf("does not conform in %.1f s%n", (System.nanoTime() - t1) / 1e9);
        System.exit(1);
      }
    } catch (Exception e) {
      e.printStackTrace();
      System.exit(2);
    } finally {
      repo.shutDown();
    }
  }

  static void update(String base, String sample, String shapes) throws Exception {
    ShaclSail shacl = new ShaclSail(new MemoryStore());
    shacl.setDashDataShapes(true);
    shacl.setEclipseRdf4jShaclExtensions(true);
    SailRepository repo = new SailRepository(shacl);
    try (SailRepositoryConnection c = repo.getConnection()) {
      c.begin();
      c.add(Path.of(shapes).toFile(), null, format(shapes), RDF4J.SHACL_SHAPE_GRAPH);
      c.commit();
      long t0 = System.nanoTime();
      c.begin(ValidationApproach.Disabled);
      c.add(Path.of(base).toFile(), null, format(base));
      c.commit();
      System.err.printf("loaded the data without validation in %.1f s%n", (System.nanoTime() - t0) / 1e9);
      Model rows = Rio.parse(new java.io.FileInputStream(sample), "", format(sample));
      if (!validated(c, "insert", () -> c.add(rows))) {
        c.begin(ValidationApproach.Disabled);
        c.add(rows);
        c.commit();
      }
      validated(c, "delete", () -> c.remove(rows));
    } catch (Exception e) {
      e.printStackTrace();
      System.exit(2);
    } finally {
      repo.shutDown();
    }
  }

  interface Write {
    void run() throws Exception;
  }

  /** One validated transaction: its time and how it ended. False when it was refused. */
  static boolean validated(SailRepositoryConnection c, String what, Write write) throws Exception {
    long t0 = System.nanoTime();
    c.begin(ValidationApproach.Auto);
    write.run();
    try {
      c.commit();
      System.err.printf("%s conforms in %.3f s%n", what, (System.nanoTime() - t0) / 1e9);
      return true;
    } catch (RepositoryException e) {
      if (!(e.getCause() instanceof ShaclSailValidationException v)) {
        throw e;
      }
      double s = (System.nanoTime() - t0) / 1e9;
      int results = v.validationReportAsModel().filter(null, SHACL.RESULT, null).size();
      c.rollback();
      System.err.printf("%s does not conform in %.3f s with %d results%n", what, s, results);
      return false;
    }
  }
}
