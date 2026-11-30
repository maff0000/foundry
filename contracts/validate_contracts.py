#!/usr/bin/env python3
"""Prove the contracts accept valid instances and reject the failures they exist to stop.

Run:  python3 -I validate_contracts.py      (needs the 'jsonschema' package)
The fixtures describe a fictional test application; they are not records of any real system.
"""
import copy
import json
import pathlib
import sys

from jsonschema import Draft202012Validator, FormatChecker

sys.dont_write_bytecode = True
sys.path.append(str(pathlib.Path(__file__).resolve().parent))
from render_checklist import render  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
SHA1, SHA256 = "a" * 40, "b" * 64


def load(name):
    schema = json.loads((HERE / name).read_text())
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


MANIFEST = {
    "schema_version": "0.1",
    "application": {"id": "sample-orders", "name": "Sample Orders (test application)", "owner": "test-owner-role",
                    "data_classification": "internal", "model_egress": "prohibited"},
    "repository": {"slug": "example-org/sample-orders", "default_branch": "main"},
    "components": [{
        "id": "api", "kind": "api", "service_name": "sample-orders-api", "source_paths": ["src/api"],
        "health": [
            {"id": "alive", "type": "liveness", "method": "http", "target": "/health/live", "expect": "status 200"},
            {"id": "orders-fresh", "type": "functional", "method": "metric",
             "target": "orders_last_success_timestamp_seconds", "expect": "recent", "max_age_seconds": 900}],
        "telemetry": {"logs": {"status": "implemented", "source": "stdout json"},
                      "metrics": {"status": "implemented", "source": "/metrics"},
                      "traces": {"status": "not_applicable", "reason": "single process, no downstream calls"}}}],
    "interfaces": {"provides": [{"contract_id": "sample.orders.v1", "protocol": "http", "version": "1"}], "consumes": []},
    "dependencies": [], "datastores": [], "schedules": [],
    "revision_attestation": {"method": "http_endpoint", "location": "/build.json"},
    "graph": {"producer": "graphify", "snapshot_convention": "engine intelligence store keyed by revision"},
    "documentation": [{"kind": "runbook", "path": "docs/runbook.md"}],
    "diagnostics": {"capabilities": ["logs.search", "metrics.query", "health.read", "graph.query"]},
    "unknowns": [],
}

DEPLOYMENT = {
    "schema_version": "0.1", "application_id": "sample-orders", "environment": "test",
    "deployed_utc": "2026-01-01T00:00:00Z", "release_authority_ref": "test fixture",
    "components": [{
        "component_id": "api", "repository": "example-org/sample-orders", "revision": SHA1,
        "build_identity": "sha256:" + SHA256, "manifest_sha256": SHA256,
        "attestation": {"observed_revision": SHA1, "observed_utc": "2026-01-01T00:01:00Z", "method": "http_endpoint"},
        "graph": {"state": "current", "producer_version": "0", "config_sha256": SHA256, "snapshot_sha256": SHA256,
                  "semantic_extraction": "NOT_PERFORMED"}}],
}

OFR = {
    "schema_version": "0.1",
    "incident": {"id": "OFR-sample-orders-20260101-001", "environment": "test", "opened_utc": "2026-01-01T01:00:00Z",
                 "status": "draft", "author_role": "VIRGIL", "author_instance": "fixture"},
    "scope": [{"application": "sample-orders", "component": "api"}], "severity": "sev3", "impact": "orders delayed",
    "timeline": [], "symptoms": ["freshness bound exceeded"],
    "evidence": [{"id": "E1", "kind": "metric", "adapter": "metrics", "query": "orders_last_success_timestamp_seconds",
                  "collected_utc": "2026-01-01T01:00:00Z", "sha256": SHA256}],
    "deployment": [{"application": "sample-orders", "deployed_revision": SHA1, "revision_evidence": "E1", "graph_state": "current"}],
    "findings": [{"statement": "last success is stale", "class": "verified", "evidence": ["E1"]}],
    "hypotheses": [{"statement": "consumer stalled", "confidence": "low", "supports": ["E1"], "contradicts": [],
                    "disproved_by": "consumer processing events in the window"}],
    "alternatives_considered": [], "missing_evidence": ["consumer logs"],
    "remediation": {"recommendation": "investigate consumer", "change_impact": "unknown"},
    "regression_tests": [], "recovery": "none proposed", "verification_required": ["freshness within bound"],
    "actions_performed": {"derived_from": "adapter_audit_log", "enforcement_profile": "enforced",
                          "enforcement_evidence_ref": "doctor run", "audit_log_ref": "audit.jsonl",
                          "audit_log_sha256": SHA256, "adapter_calls": 1, "mutating_calls": 0, "reads": ["metrics query"]},
    "analysis": {"agent_runtime": "fixture", "model": "fixture-model", "inference_location": "local",
                 "data_class": "operational", "model_qualification_ref": "qualification record"},
    "authority": "RECOMMENDATION_ONLY",
    "handling": {"classification": "internal", "redaction_applied": True, "retain_until": "2026-04-01"},
}


INFRA = {
    "schema_version": "0.2", "environment_id": "sample-test", "customer_scope": "sample-customer", "host_ref": "infra-a",
    "assessed_utc": "2026-01-01T00:00:00Z", "search_scope": "all containers, networks and volumes on the fixture host",
    "infrastructure_root": "/example/virgil", "bundle_digest": "sha256:" + SHA256,
    "installation_grant_ref": "grant record",
    "services": [
        {"name": "virgil-prometheus", "capability": "metrics", "mandatory": True, "ownership": "virgil_managed",
         "state": "healthy", "action": "provisioned", "version": "0", "image_digest": "sha256:" + SHA256,
         "labels_verified": True, "functional_evidence_ref": "metric query"},
        {"name": "customer-logs", "capability": "logs", "mandatory": True, "ownership": "external",
         "state": "healthy", "action": "reused", "version": "0", "functional_evidence_ref": "marker round trip",
         "reuse_approval_ref": "approval record"}],
}

HOSTS = {
    "schema_version": "0.1", "project_id": "sample-orders", "record_version": 1,
    "approved_by_role": "product_owner", "approval_ref": "approval record",
    "hosts": [
        {"host_ref": "build-a", "identity": {"hostname": "build-a.example", "machine_id_sha256": SHA256},
         "classes": ["development", "testing"], "class_approval_ref": "approval record"},
        {"host_ref": "model-a", "identity": {"hostname": "model-a.example", "machine_id_sha256": "c" * 64},
         "classes": ["inference"], "class_approval_ref": "approval record"}],
    "activities": {"develop": "build-a", "build": "build-a", "test": "build-a", "inference": "model-a"},
}

REQUIRED_CLASS = {"develop": "development", "build": "development", "index": "development", "test": "testing",
                  "infrastructure": "shared_infrastructure", "inference": "inference", "run": "application_runtime",
                  "production": "production"}


def host_decision(record, activity, observed, record_version):
    """Reference semantics of the build-host standard for the examples below. This enforces nothing."""
    if record is None or record.get("record_version") != record_version:
        return "BLOCKED: no record of the version named by the Work Order"
    ref = record["activities"].get(activity)
    host = next((h for h in record["hosts"] if h["host_ref"] == ref), None)
    if host is None:
        return "BLOCKED: no designated host"
    if observed != host["identity"]:
        return "BLOCKED: executing machine is not the designated host"
    if REQUIRED_CLASS.get(activity) not in host["classes"]:
        return "BLOCKED: designated host lacks the required class"
    return "ALLOWED"


DATA_AUTHORITY = {
    "schema_version": "0.1", "id": "DPA-sample-001", "customer": "sample-customer", "environment": "test",
    "provider": "sample-provider", "data_class": "operational", "data_scope": ["logs"], "redaction_required": True,
    "authorised_by_role": "data_owner", "evidence_ref": "fixture", "granted_utc": "2026-01-01T00:00:00Z",
    "expires_utc": "2026-02-01T00:00:00Z",
}


def change(doc, path, value):
    out = copy.deepcopy(doc)
    node = out
    for key in path[:-1]:
        node = node[key]
    if value is DELETE:
        del node[path[-1]]
    else:
        node[path[-1]] = value
    return out


DELETE = object()
CASES = {
    "operations-manifest.schema.json": (MANIFEST, {
        "graph missing": (["graph"], DELETE),
        "functional check without freshness bound": (["components", 0, "health", 1, "max_age_seconds"], DELETE),
        "not_applicable signal without reason": (["components", 0, "telemetry", "traces"], {"status": "not_applicable"}),
        "deployed revision smuggled into source file": (["revision"], SHA1),
        "unknown diagnostic capability": (["diagnostics", "capabilities"], ["shell.execute"]),
        "model egress undeclared": (["application", "model_egress"], DELETE)}),
    "deployment-record.schema.json": (DEPLOYMENT, {
        "abbreviated revision": (["components", 0, "revision"], "abc1234"),
        "current graph without provenance": (["components", 0, "graph"], {"state": "current"}),
        "no release authority": (["release_authority_ref"], DELETE),
        "semantic understanding claimed": (["components", 0, "graph", "semantic_extraction"], "PERFORMED"),
        "unknown graph state": (["components", 0, "graph", "state"], "probably_current")}),
    "ofr.schema.json": (OFR, {
        "mutating call under enforced profile": (["actions_performed", "mutating_calls"], 1),
        "advisory profile claiming zero mutations": (["actions_performed"], dict(OFR["actions_performed"], enforcement_profile="advisory")),
        "actions block self-declared": (["actions_performed"], {"mutations": "NONE", "reads": []}),
        "report claiming implementation authority": (["authority"], "IMPLEMENT"),
        "verified finding without evidence": (["findings", 0, "evidence"], []),
        "hypothesis without disproof condition": (["hypotheses", 0, "disproved_by"], DELETE),
        "bad timestamp": (["incident", "opened_utc"], "yesterday"),
        "external inference without data authority": (["analysis", "inference_location"], "external"),
        "operational analysis by an unqualified model": (["analysis", "model_qualification_ref"], DELETE),
        "analysis provenance missing": (["analysis"], DELETE)}),
    "infrastructure-record.schema.json": (INFRA, {
        "managed service outside the namespace": (["services", 0, "name"], "prometheus"),
        "healthy without functional evidence": (["services", 0, "functional_evidence_ref"], DELETE),
        "name accepted without ownership labels": (["services", 0, "labels_verified"], False),
        "provisioned without an installation grant": (["installation_grant_ref"], DELETE),
        "unhealthy service reused": (["services", 0, "state"], "unhealthy"),
        "foreign conflict reused": (["services", 0, "state"], "conflict"),
        "external reuse without approval": (["services", 1, "reuse_approval_ref"], DELETE),
        "external service provisioned": (["services", 1, "action"], "provisioned"),
        "discovery scope unstated": (["search_scope"], DELETE),
        "installation host unstated": (["host_ref"], DELETE)}),
    "host-record.schema.json": (HOSTS, {
        "unknown host class": (["hosts", 0, "classes"], ["general_purpose"]),
        "host with no class": (["hosts", 0, "classes"], []),
        "identity by name only": (["hosts", 0, "identity", "machine_id_sha256"], DELETE),
        "approval by an agent role": (["approved_by_role"], "orchestrator"),
        "class without approval": (["hosts", 0, "class_approval_ref"], DELETE),
        "unknown activity": (["activities", "experiment"], "build-a"),
        "record without version": (["record_version"], DELETE)}),
    "data-processing-authorisation.schema.json": (DATA_AUTHORITY, {
        "blanket provider": (["provider"], "any"),
        "blanket customer": (["customer"], "*"),
        "no expiry": (["expires_utc"], DELETE),
        "no data scope": (["data_scope"], []),
        "granted by an agent role": (["authorised_by_role"], "orchestrator")}),
}

failed = 0
for name, (good, bad) in CASES.items():
    validator = load(name)
    errors = [e.message for e in validator.iter_errors(good)]
    print(f"{'PASS' if not errors else 'FAIL'}  {name}: valid instance accepted {errors[:3] if errors else ''}")
    failed += bool(errors)
    for label, (path, value) in bad.items():
        rejected = not validator.is_valid(change(good, path, value))
        print(f"{'PASS' if rejected else 'FAIL'}  {name}: rejects {label}")
        failed += not rejected

BUILD = HOSTS["hosts"][0]["identity"]
MODEL = HOSTS["hosts"][1]["identity"]
INFERENCE_BUILD = change(HOSTS, ["activities", "build"], "model-a")
DECISIONS = {
    "designated host builds": (HOSTS, "build", BUILD, 1, True),
    "designated host tests": (HOSTS, "test", BUILD, 1, True),
    "different host refused": (HOSTS, "build", MODEL, 1, False),
    "same name, different machine refused": (HOSTS, "build", dict(BUILD, machine_id_sha256="d" * 64), 1, False),
    "same machine, different name refused": (HOSTS, "build", dict(BUILD, hostname="other.example"), 1, False),
    "inference host designated to build refused": (INFERENCE_BUILD, "build", MODEL, 1, False),
    "activity without a designated host refused": (HOSTS, "index", BUILD, 1, False),
    "unknown activity refused": (HOSTS, "experiment", BUILD, 1, False),
    "missing record refused": (None, "build", BUILD, 1, False),
    "stale record version refused": (HOSTS, "build", BUILD, 2, False),
    "no fallback when the designated host is not this one": (change(HOSTS, ["hosts", 1, "classes"], ["inference", "development"]), "build", MODEL, 1, False),
}
for label, (record, activity, observed, version, allowed) in DECISIONS.items():
    result = host_decision(record, activity, observed, version)
    ok = (result == "ALLOWED") is allowed
    print(f"{'PASS' if ok else 'FAIL'}  host decision: {label} ({result})")
    failed += not ok

checklist = json.loads((HERE / "commissioning-checklist.json").read_text())
ids = [i["id"] for i in checklist["items"]]
states = set(checklist["result_states"])
checks = {"checklist ids unique": len(ids) == len(set(ids)),
          "every item has a section": all(i["section"] in checklist["sections"] for i in checklist["items"]),
          "deferral state defined": "AWAITING_SOURCE" in states and any(i["deferrable_until_source"] for i in checklist["items"]),
          "readable copy matches the JSON": render(checklist) == (HERE / "commissioning-checklist.md").read_text()}
for label, ok in checks.items():
    print(f"{'PASS' if ok else 'FAIL'}  checklist: {label}")
    failed += not ok
print(f"{failed} failure(s)")
sys.exit(1 if failed else 0)
