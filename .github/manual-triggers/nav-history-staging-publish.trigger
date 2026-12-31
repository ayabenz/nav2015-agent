request: validate pending-checkpoint implementation and actual source-SHA-bound S3 runtime install with MCP tools
namespace: history/staging
primary-activation: prohibited
sequence: 4

request: validate bounded SQLite retention dry-run, source SHA and MCP runtime
scope: targeted tests plus staging roundtrip only
sequence: storage-optimization-1

request: apply safe bounded staging SQLite generation cleanup after full tests
scope: private history only; preserve protected manifests, current MCP and source
sequence: storage-optimization-2
