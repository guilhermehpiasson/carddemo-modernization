"""Verifica cobertura e rastreabilidade do catálogo usado pelo site."""

import csv
import json
import unittest
from collections import Counter
from unittest.mock import patch

from export_backlog import BACKLOG_DIR, CSV_NAME, COLUMNS, items, validate_backlog
from generate_site import DOCS, SITE, TEMPLATES, build, catalog


class SiteCatalogTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = build()
        cls.entities = cls.data["entities"]
        cls.edges = set(map(tuple, cls.data["edges"]))

    def test_covers_inventory_and_every_cataloged_dataset(self):
        counts = Counter(entity["kind"] for entity in self.entities.values())
        self.assertEqual(counts["programa"], len(catalog("programs")))
        self.assertEqual(counts["copybook"], len(catalog("copybooks")))
        self.assertEqual(counts["bms"], len(catalog("bms_maps")))
        self.assertEqual(counts["jcl"], len(catalog("jcl_jobs")))
        self.assertEqual(counts["transacao"], 25)
        expected_datasets = {ds for job in catalog("jcl_jobs") + catalog("jcl_procs") for ds in job["datasets"]}
        expected_datasets.update(f["dsname"] for entry in catalog("csd_resources") for f in entry["resources"].get("FILE", []))
        self.assertEqual({e["name"] for e in self.entities.values() if e["kind"] == "dataset"}, expected_datasets)
        self.assertTrue(all(e.get("target") for e in self.entities.values()
                            if e["kind"] in ("programa", "jcl", "proc", "dataset")))

    def test_online_access_has_source_evidence_and_distinguishes_read_write(self):
        account = self.entities["programa/COACTUPC"]
        io = {(direction, op, value) for _, direction, op, value, _ in account["accesses"]}
        self.assertIn(("Entrada", "CICS RECEIVE", "CACTUPA"), io)
        self.assertIn(("Entrada", "CICS READ", "ACCTDAT"), io)
        self.assertIn(("Saída", "CICS REWRITE", "ACCTDAT"), io)
        self.assertIn(("Entrada", "LINKAGE", "DFHCOMMAREA"), io)
        self.assertIsNone(self.entities["transacao/CDV1"]["program"])

    def test_graph_resolves_programs_datasets_copybooks_and_utility_dispatch(self):
        self.assertTrue(all(origin in self.entities and dest in self.entities for origin, dest, _ in self.edges))
        self.assertIn(("transacao/CAUP", "programa/COACTUPC", "Programa no CSD"), self.edges)
        self.assertIn(("programa/COACTUPC", "copybook/cpy/COCOM01Y.cpy", "COPY"), self.edges)
        self.assertIn(("programa/COACTUPC", "dataset/AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS", "CICS REWRITE"), self.edges)
        self.assertIn(("jcl/app-authorization-ims-db2-mq/jcl/CBPAUP0J.jcl", "programa/CBPAUP0C",
                       "Programa via utilitário"), self.edges)
        self.assertIn(("programa/CBTRN02C", "dataset/AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS",
                       "Entrada / Saída · DD ACCTFILE"), self.edges)

    def test_import_writes_records_declared_by_copybooks_under_file_descriptions(self):
        program = self.entities["programa/CBIMPORT"]
        writes = {name for _, direction, op, name, kind in program["accesses"]
                  if (direction, op, kind) == ("Saída", "COBOL WRITE", "DD")}
        self.assertEqual(writes, {"CUSTOUT", "ACCTOUT", "XREFOUT", "TRNXOUT", "CARDOUT", "ERROUT"})

    def test_fraud_link_commarea_is_bidirectional(self):
        program = self.entities[self.entities["transacao/CPVD"]["program"]]
        directions = [direction for _, direction, op, name, kind in program["accesses"]
                      if (op, name, kind) == ("CICS LINK", "WS-FRAUD-DATA", "COMMAREA")]
        self.assertEqual(directions, ["Saída", "Entrada"])

    def test_schedulings_are_kept_separate(self):
        self.assertIn(["POSTTRAN", "WAITSTEP", "030"], self.data["ca7"])
        self.assertIn(["CLOSEFIL", "TRANBKP"], self.data["controlm"]["DAILY-TransactionBackup"])
        self.assertIn(["MNTTRDB2", "TRANEXTR"], self.data["controlm"]["WEEKLY-TransactionTypesDBRefresh"])
        self.assertEqual(self.data["controlm"]["WEEKLY-DisclosureGroupsRefresh"], [
            ["MNTTRDB2", "CLOSEFIL"], ["CLOSEFIL", "DISCGRP"], ["DISCGRP", "WAITSTEP"], ["WAITSTEP", "OPENFIL"],
        ])
        self.assertEqual(self.data["batch_script"][0], "jcl/jcl/CLOSEFIL.jcl")
        self.assertEqual(self.data["batch_script"][-1], "jcl/jcl/OPENFIL.jcl")

    def test_online_report_submits_inline_job_and_calls_proc(self):
        report = self.data["report_submission"]
        self.assertEqual(report["name"], "TRNRPT00")
        self.assertEqual(report["source"], "cbl/CORPT00C.cbl")
        self.assertEqual(report["proc"], "proc/proc/TRANREPT.prc")
        self.assertIn(("programa/CORPT00C", report["proc"], "Submete TRNRPT00 via TDQ JOBS"), self.edges)

    def test_repeated_jcl_step_names_have_distinct_source_lines(self):
        steps = self.entities["jcl/jcl/TRANREPT.jcl"]["definition"]["steps"]
        reproc, sort = [s for s in steps if s["step"] == "STEP05R"]
        self.assertEqual((reproc["proc"], reproc["line"]), ("REPROC", 23))
        self.assertEqual((sort["pgm"], sort["line"]), ("SORT", 37))

    def test_jcl_step_count_mismatch_names_the_source(self):
        def stale_catalog(name):
            items = catalog(name)
            if name == "jcl_jobs":
                next(item for item in items if item["file"] == "jcl/TRANREPT.jcl")["steps"].pop()
            return items

        with patch("generate_site.catalog", side_effect=stale_catalog):
            with self.assertRaisesRegex(ValueError, r"jcl/TRANREPT\.jcl: .* cataloged steps"):
                build()

    def test_jcl_proc_overrides_keep_qualified_dds_and_continued_datasets(self):
        job = "jcl/jcl/TRANBKP.jcl"
        step = next(s for s in self.entities[job]["definition"]["steps"] if s["proc"] == "REPROC")
        self.assertEqual([(dd["dd"], dd["dsn"], dd["disp"]) for dd in step["dds"]], [
            ("PRC001.FILEIN", "AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS", "SHR"),
            ("PRC001.FILEOUT", "AWS.M2.CARDDEMO.TRANSACT.BKUP(+1)", "(NEW,CATLG,DELETE)"),
        ])
        self.assertIn((job, step["dds"][1]["dataset"], "DD PRC001.FILEOUT"), self.edges)

    def test_committed_site_matches_current_sources(self):
        for name in ("index.html", "style.css", "site.js", "graph.js"):
            self.assertEqual((SITE / name).read_bytes(), (TEMPLATES / name).read_bytes())
        payload = (SITE / "data.js").read_text(encoding="utf-8").strip()
        self.assertEqual(json.loads(payload.removeprefix("window.CARDDEMO = ").removesuffix(";")), self.data)
        self.assertTrue(all((DOCS / filename).is_file() for filename in self.data["docs"].values()))

    def test_backlog_artifacts_and_csv_preserve_item_hierarchy(self):
        artifact_names = Counter(e["name"] for e in self.entities.values())
        qualified_names = {f"{e['kind']}:{e['name']}" for e in self.entities.values()}
        self.assertEqual((SITE / CSV_NAME).read_bytes(), (BACKLOG_DIR / CSV_NAME).read_bytes())
        with (SITE / CSV_NAME).open(encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            self.assertEqual(tuple(reader.fieldnames), COLUMNS)
            rows = list(reader)
        expected_items = list(items(self.data["backlog"]))
        self.assertEqual(len(rows), len(expected_items))
        for row, (kind, parent, item) in zip(rows, expected_items):
            with self.subTest(item=item["id"]):
                self.assertEqual(row["ID"], item["id"])
                self.assertEqual(row["Work Item Type"], "Sub-task" if kind == "Task" else kind)
                self.assertEqual(row["Parent"], parent["id"] if parent else "")
                self.assertEqual(row["Acceptance Criteria"].splitlines(), item.get("acceptance_criteria", []))
                for reference in item["legacy_artifacts"]:
                    if ":" in reference:
                        self.assertIn(reference, qualified_names)
                    else:
                        self.assertEqual(artifact_names[reference], 1, reference)

    def test_backlog_rejects_an_epic_estimate_that_differs_from_story_points(self):
        schema = json.loads((BACKLOG_DIR / "backlog.schema.json").read_text(encoding="utf-8"))
        backlog = json.loads((BACKLOG_DIR / "backlog.json").read_text(encoding="utf-8"))
        backlog["epics"][0]["stories"][0]["estimate"] += 1
        with self.assertRaisesRegex(ValueError, "EP-01: estimativa deve ser a soma"):
            validate_backlog(backlog, schema)

    def test_backlog_rejects_missing_criteria_and_circular_dependencies(self):
        schema = json.loads((BACKLOG_DIR / "backlog.schema.json").read_text(encoding="utf-8"))
        backlog = json.loads((BACKLOG_DIR / "backlog.json").read_text(encoding="utf-8"))
        story = backlog["epics"][0]["stories"][0]
        criteria = story.pop("acceptance_criteria")
        with self.assertRaisesRegex(ValueError, "acceptance_criteria"):
            validate_backlog(backlog, schema)
        story["acceptance_criteria"] = criteria
        story["dependencies"].append(story["id"])
        with self.assertRaisesRegex(ValueError, "Dependência circular"):
            validate_backlog(backlog, schema)


if __name__ == "__main__":
    unittest.main()
