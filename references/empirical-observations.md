# Empirical observations of the S3NS API surface

Facts on this page come from probing the live S3NS (`s3nsapis.fr`) API surface, not from
the documentation. They complement the scraped docs. They never override them, except where
a functional test (a real call that succeeded or failed) says otherwise.

How to read an entry:

- Each entry is dated and states its evidence. The surface changes over time, so re-check
  anything older than a few months before relying on it.
- **Hypothesis** marks a conclusion the evidence suggests but does not prove.
- An entry states what is true now. When new evidence refutes one, the entry is rewritten,
  not annotated: agents load this page, and a refuted claim kept as history is noise.
- Project, organization and account identifiers are deliberately omitted.

Evidence strength, weakest first:

| Tier | What it proves | What it does not prove |
|------|----------------|------------------------|
| Schema (discovery document lists the method) | The universe publishes a document for the API | That the method is served |
| DNS (`<api>.s3nsapis.fr` resolves) | The API host is routed | That the service is available or offered |
| Liveness (unauthenticated or authenticated probe) | A handler exists behind the route | That the feature works end to end |
| Functional (a real call succeeds) | The feature works | Anything about other features |

## Discovery documents are often verbatim copies of public Google Cloud

**2026-07.** Of the 70 discovery documents S3NS served, **39 were exact copies** of the
public Google Cloud document (no method omitted) and 31 were tailored. `storage` was a copy.
`bigquery` (27 methods omitted), `cloudasset` (72) and `artifactregistry` (115) were tailored.

The S3NS `compute` document includes `globalForwardingRules.insert`, `globalAddresses` and
global `urlMaps`, while the Load Balancing differences page says global load balancers are
not available.

Documents also drift. The `pubsub` document was tailored (about 70 methods omitted), and a
later refresh served a full copy.

⇒ A method listed in an S3NS discovery document is **not** evidence that the method is
served. Use the `tpc-differences` pages, or a probe.

## DNS resolution proves routing, not availability

**2026-11-08.** These hosts resolve:

- `spanner`, `cloudbuild` and `cloudasset`, listed as **À venir** (upcoming) on PREMI3NS.
- `bigquerydatatransfer` and `bigquerydatapolicy`, which the BigQuery differences page lists
  as unavailable.
- `iamcredentials`.

A random control name (`<random>.s3nsapis.fr`) returns NXDOMAIN, so this is not a wildcard
record.

⇒ NXDOMAIN means the API is absent. A resolving host means only that it is routed.

## Liveness status codes need a control probe

**2026-07.** Unauthenticated probes against real method URLs returned a mix of codes, not a
blanket response. Examples: `storage.objects.compose` returned 400,
`storage.buckets.lockRetentionPolicy` returned 401, `bigquery.jobs.query` returned 400, and
the three `pubsub` methods probed returned 403.

| Status | Meaning |
|--------|---------|
| 400, 405 | The request reached a handler: strong sign the method is served |
| 401, 403 | Authentication gate: weak, because it may be a blanket gate. Compare with a control |
| 404 | Ambiguous on its own. Compare with a made-up method on the same host |
| 501, or a "not implemented" body | Not served |

The control probe is a made-up method path on the same host. If the real method answers
exactly like the control, treat it as not served.

## Anywhere Cache is not served

**Recorded 2026-11-08.** With valid credentials, `storage.anywhereCaches.get` and
`storage.anywhereCaches.list` return `404 route not found`. That is the same response as the
made-up control method on `storage.s3nsapis.fr`. No S3NS page mentions Anywhere Cache.

⇒ Treat Anywhere Cache as unavailable on S3NS, even though the `storage` discovery document
lists its methods.

## The offered-services list grows over time

**2026-08-17 to 2026-11-11.** Repeated captures of `gcloud services list --available` on one
project show S3NS adding services progressively. None was removed:

| Date first offered | APIs |
|--------------------|------|
| 2026-08-17 | `aiplatform`, `secretmanager` |
| 2026-09-08 | `run` |
| 2026-10-19 | `bigtable`, `bigtableadmin`, `cloudasset`, `cloudquotas`, `composer`, `dataproc`, `dataproc-control`, `file`, `networkservices`, `storagetransfer` |
| 2026-10-26 | `cloudbuild` |

On 2026-11-11 the list had 48 APIs. Mapped to PREMI3NS, 20 back **Qualifié SecNumCloud 3.2**
services, 9 back services in **Qualification en cours**, and 4 back **À venir** (upcoming)
services: `spanner`, `cloudbuild`, `cloudasset` and `networkconnectivity`. So the list is not
limited to the qualified perimeter, and an upcoming service can be offered before PREMI3NS
marks it available.

The effective `gcp.restrictServiceUsage` org policy on that project is `allowAll: true`, so
no org policy narrows the list.

⇒ A service missing from `services list --available` is **not** unavailable on S3NS. The
list changes: re-capture it before concluding anything, and check the docs and the PREMI3NS
status.

## Signed URLs: HMAC and V4 via `signBlob` both work

**2026-07, functional.** `gcloud storage sign-url` with an HMAC key worked on an S3NS
machine. `storage.projects.hmacKeys.create` is served.

**2026-11-08.** The V4 path needs `iamcredentials.projects.serviceAccounts.signBlob`.
`iamcredentials` resolves and PREMI3NS lists *Service Account Credentials* as qualified.

**2026-11-11, functional.** `gcloud storage sign-url --impersonate-service-account=SA`
produced a V4 signed URL through `signBlob`, and a request to that URL returned HTTP 200.

## GKE Autopilot: Spot VMs, A3 H100 (`-nolssd`) and the GKE 1.36 threshold

**2026-11-30, functional.** Probed on a live GKE Autopilot cluster and Compute Engine project
in `u-france-east1`:

- **Available A3 and C4 machine types:** `gcloud compute machine-types list` in
  `u-france-east1` returns `a3-highgpu-1g-nolssd`, `a3-highgpu-2g-nolssd`,
  `a3-highgpu-4g-nolssd`, `a3-highgpu-8g-nolssd`, and `a3-edgegpu-8g-nolssd` in zones
  `u-france-east1-b` and `u-france-east1-c` only (not `-a`). `C4` VMs also run in
  `u-france-east1` (a `c4-highcpu-2` Spot VM observed `RUNNING`).
- **Spot VMs work on GKE Autopilot (including A3 GPUs):** The built-in `autopilot-spot`
  `ComputeClass` reports `Health: Crd is healthy.`, and custom A3 `ComputeClass`es with
  `spot: true` provisioned live `Ready` Spot nodes (`cloud.google.com/gke-provisioning=spot`,
  `cloud.google.com/gke-spot=true`) for `a3-highgpu-1g-nolssd`, `a3-highgpu-8g-nolssd`, and
  `a3-edgegpu-8g-nolssd`, running GPU pods end to end.
- **GKE 1.36 unlocks partial A3 (`1g`/`2g`/`4g`):**
  - On GKE `1.35.6-gke.1250000` (`STABLE`), `a3-highgpu-{1,2,4}g-nolssd` reported
    `MachineTypeNotFound` in `ComputeClass.status.conditions`; only `a3-highgpu-8g-nolssd` and
    `a3-edgegpu-8g-nolssd` reported `Healthy` and scaled up.
  - After upgrading the same cluster to GKE `1.36.4-gke.2377000` (`REGULAR`), all three
    partial types (`a3-highgpu-{1,2,4}g-nolssd`) flipped to `Health: Crd is healthy.`, and
    `a3-highgpu-1g-nolssd` provisioned live `Ready` nodes in **both Spot and On-Demand**
    (On-Demand succeeded on S3NS even though generic Compute Engine docs restrict partial A3
    types to Spot/Flex-start).
- **Explicit `-nolssd` `machineType` is mandatory:** Requesting GPUs via
  `cloud.google.com/gke-accelerator: nvidia-h100-80gb` alone, or via a `ComputeClass` with
  `gpu:` only (no `machineType`), emits `NotTriggerScaleUp` because Autopilot maps to
  Local-SSD `a3-highgpu-*` types unavailable in `u-france-east1`.
- **Warden rejects `storage.bootDiskType: hyperdisk-balanced` in `ComputeClass`:** Setting it
  fails admission (`allowed boot disk types: [pd-balanced]`). Omitting `storage.bootDiskType`
  passes admission and provisions A3 nodes with `cloud.google.com/gke-boot-disk: hyperdisk-balanced`.

⇒ On S3NS GKE Autopilot, treat Spot VMs as available, require GKE >= `1.36` for partial A3
(`1g`/`2g`/`4g`), always specify `-nolssd` `machineType` explicitly in `ComputeClass`, and
omit `storage.bootDiskType`.

## Compute Engine MIG Autohealing: regional health checks only and sovereign probe IP range

**2026-12-08, functional.** Probed on a live regional Managed Instance Group in `u-france-east1`:

- **Global health checks (`--global`) send zero probes:** The Compute Engine API accepts
  creating a global health check and attaching it to a regional MIG, but no global probers
  run on S3NS. Instances remain permanently in `detailedHealthState: UNKNOWN` with zero
  packets reaching the VM (even with an `ALLOW tcp:443 0.0.0.0/0` logged rule), causing
  the MIG to recreate healthy VMs continuously once `initialDelay` expires.
- **Regional health checks (`--region=u-france-east1`) work immediately:** Switching the
  same MIG to a regional health check delivers `User-Agent: GoogleHC/1.0` probes within
  ~1 second and transitions instances to `HEALTHY`.
- **Firewall source range is `177.222.80.0/23`:** Probes arrived from `177.222.80.56`–`58`
  (IPv6: `2a13:7500:8301:b029:0:2b::/96`), **not** public GCP's `130.211.0.0/22` and
  `35.191.0.0/16` (still shown in the unpatched S3NS autohealing guide).

⇒ Always use **regional** health checks (`--region=u-france-east1`) for S3NS MIG
autohealing and allow ingress from `177.222.80.0/23`.

## Private Service Connect (PSC) endpoints to S3NS APIs (`all-apis` and `vpc-sc`)

**2026-12-07, functional.** Probed on a VPC in `u-france-east1` with a private VM (no external
IP, Private Google Access disabled):

- Creating global PSC forwarding rules targeting both `all-apis` and `vpc-sc` succeeded.
- Service Directory automatically created the private DNS zone `p.s3nsapis.fr.` mapping
  `<service>-<endpoint>.p.s3nsapis.fr` to the internal PSC address.
- Authenticated HTTPS requests from the private VM reached S3NS APIs end to end over the
  PSC endpoint.

⇒ PSC endpoints for S3NS APIs (`all-apis` and `vpc-sc`) are functional end to end, with
automatic `p.s3nsapis.fr.` DNS registration.

## NCC propagation of global S3NS API PSC endpoints works end to end

**2026-12-16, functional.** Probed on `networkconnectivity.s3nsapis.fr` in `u-france-east1`
with an A/B control-plane + data-plane test across two VPC spokes (neither subnet having
Private Google Access, consumer VM in `vpc_b` having no external IP and no local PSC endpoint):

- **Control plane:** Creating an NCC hub with `exportPsc: true` and
  `exportPscConfig: { publishedServicesAndRegionalGoogleApis: true, globalGoogleApis: true }`
  succeeds (`HTTP 200`, fields persisted on `GET`). Once a spoke VPC carrying a global
  `all-apis` PSC endpoint is attached, the hub's `default` route table automatically creates
  an `ACTIVE` `/32` route of type `PSC_GLOBAL_GAPI` pointing to the producer spoke VPC
  (this route is visible in the NCC route table, not in `gcloud compute routes list` on
  consumer spokes).
- **Data plane (A/B proof):**
  - With `globalGoogleApis: true`, HTTPS requests from the private VM in `vpc_b` targeting
    the propagated PSC IP reached `storage.s3nsapis.fr` (`HTTP/2 400`, `x-guploader-uploadid`)
    and `compute.s3nsapis.fr` (`HTTP 404`) with valid CA TLS verification (`SSL_VERIFY=0`).
  - After patching the hub to `exportPscConfig.globalGoogleApis: false`, the
    `PSC_GLOBAL_GAPI` `/32` route disappeared from the NCC route table and subsequent probes
    from the VM in `vpc_b` immediately timed out (`curl (28)`).
- **DNS is not propagated:** As on public Google Cloud, the automatic `p.s3nsapis.fr.`
  Service Directory zone remains scoped to the VPC hosting the PSC endpoint; consumer spokes
  need their own private Cloud DNS zone (or DNS peering/forwarding) mapping `*.s3nsapis.fr`
  to the propagated PSC IP.

⇒ Contrary to the current S3NS `vpc/docs/tpc-differences` (2026-12-12) and
`network-connectivity-center/tpc-differences` (2026-12-10) pages, NCC propagation of global
S3NS API PSC endpoints works end to end when `exportPsc=true` **and**
`exportPscConfig.globalGoogleApis=true` (`--export-psc --export-psc-global-google-apis`) are
both enabled. Because the official `tpc-differences` pages still mark it unavailable, confirm
support status with S3NS support before relying on it in production.

## PSC backends (regional LB) work for published services and are rejected for S3NS APIs

**2026-12-16, functional.** Probed on `compute.s3nsapis.fr` in `u-france-east1` across two
isolated VPCs (no VPC peering, no NCC, no external IP or Private Google Access on the
consumer VM):

- **Published services (`ServiceAttachment`) work end to end:**
  - **Producer VPC:** Regional L4 Internal Passthrough LB (`INTERNAL`, regional HTTP health
    check, ingress allowed from `177.222.80.0/23` and the `PRIVATE_SERVICE_CONNECT` NAT
    subnet) exposed via a `ServiceAttachment` (`ACCEPT_AUTOMATIC`).
  - **Consumer VPC:** `REGIONAL_MANAGED_PROXY` subnet, regional `PRIVATE_SERVICE_CONNECT`
    NEG targeting the `ServiceAttachment`, attached to a Regional Internal Application Load
    Balancer (`INTERNAL_MANAGED`). Both the `ServiceAttachment.connectedEndpoints` and
    `NEG.pscData.pscConnectionStatus` transitioned to `ACCEPTED`.
  - **Data plane:** After ~55 s of regional Envoy LB convergence, HTTP requests from a
    private consumer VM to the LB VIP returned `HTTP/1.1 200 OK` with the producer's body
    and custom header plus `via: 1.1 google`, while direct requests to the producer ILB IP
    timed out (`curl (28)`), confirming traffic traversed the PSC backend tunnel exclusively.
- **S3NS API targets are rejected:** Creating a regional `PRIVATE_SERVICE_CONNECT` NEG with
  `--psc-target-service=storage.s3nsapis.fr` or
  `--psc-target-service=u-france-east1-storage.s3nsapis.fr` fails with
  `Invalid value for field 'resource.pscTargetService'`.

⇒ On S3NS, PSC backends via a regional Load Balancer (`INTERNAL_MANAGED` / regional Envoy)
work end to end for **published services** (`ServiceAttachment`), and remain unavailable for
**Google/S3NS API** targets (use a global PSC endpoint targeting `all-apis` or `vpc-sc`
instead).

## Cloud Filestore: Regional 1 TiB performance flag and Instance Replication unavailable

**2026-12-09, functional.** Probed on `file.s3nsapis.fr` in `u-france-east1`:

- **Regional tier + snapshots work:** Provisioning a `REGIONAL` 1 TiB instance over
  `DIRECT_PEERING` succeeds when an explicit performance flag is supplied (for example
  `--performance=max-iops=12000`), and snapshots reach `state: READY`.
- **Instance Replication is unavailable and hangs if attempted:** `file v1` omits
  `pauseReplica` and `resumeReplica` (while `v1beta1` still mirrors them). Creating a
  same-region standby replica with `--source-instance` is not rejected at pre-flight and
  hangs in `state: CREATING` for ~55 minutes (blocking `filestore instances delete --force`
  until cancelled or timed out).

⇒ On S3NS Filestore, pass `--performance=max-iops=12000` for 1 TiB Regional instances and
treat Instance Replication (`--source-instance`, `promoteReplica`, `pauseReplica`,
`resumeReplica`) as unavailable.

## Cloud SQL: Enterprise Plus C3 tier naming (`db-perf-optimized-C-*`) and PSC

**2026-12-09, functional.** Probed on `sqladmin.s3nsapis.fr` in `u-france-east1`:

- PostgreSQL 16 `ENTERPRISE_PLUS` instances provision cleanly with machine type
  **`db-perf-optimized-C-4`** (not `db-perf-optimized-N-*`), `HYPERDISK_BALANCED` storage,
  and Private Service Connect (`--enable-private-service-connect`).
- Point-in-time recovery (PITR), read replicas, connectors, and import/export all succeeded.

⇒ Use `db-perf-optimized-C-*` machine types with `HYPERDISK_BALANCED` and PSC for Cloud SQL
Enterprise Plus on S3NS.

## Cloud IAP returns HTTP 501 UNIMPLEMENTED

**2026-12-09, liveness.** Authenticated calls to `iap.s3nsapis.fr`
(`v1` `projects.iap_tunnel.locations.destGroups.list`) return **`HTTP 501 UNIMPLEMENTED`**
with message *"This API is not currently supported in Partner Clouds"*, even when `iap`
appears in `gcloud services list --available`.

⇒ Treat Cloud IAP as unavailable on S3NS.

## Cloud Run Functions (deploy from source via Cloud Build) and `--build-service-account` bug

**2026-12-18, functional.** Probed on `run.s3nsapis.fr` and `cloudbuild.s3nsapis.fr` in
`u-france-east1` after Cloud Run functions and source deployments became documented available
on 2026-12-17:

- **Source deployment + Buildpacks work end to end:** Deploying a Python HTTP function with
  `gcloud run deploy --source . --function=... --base-image=python312 --region=u-france-east1`
  auto-creates the `cloud-run-source-deploy` Artifact Registry repository, builds via Cloud
  Build buildpacks on the sovereign base image
  `docker.s3nsregistry.fr/s3ns-system/serverless-runtimes-tpc/ubuntu-22/runtimes/python312`,
  and serves 100% traffic on `*.u-france-east1.s3nsrun.fr` (~23 s).
- **Direct VPC Egress is mandatory even for functions:** Omitting `--network`, `--subnet`, and
  `--vpc-egress=all-traffic` fails validation with
  `metadata.annotations: run.googleapis.com/vpc-access-egress must be set to 'all-traffic'`.
- **Custom `--build-service-account` hits a sovereign universe catch-22 bug:**
  - Passing `projects/s3ns:<project>/serviceAccounts/<sa>` succeeds in Cloud Build
    (`Building Container... done`) but is then rejected by Cloud Run annotation validation:
    `Invalid format for build service account ... Should be matching ^projects/[a-z0-9-]+/serviceAccounts/[^/]+$`
    (the regex rejects the `:` in universe-prefixed project IDs).
  - Passing `projects/<PROJECT_NUMBER>/serviceAccounts/<sa>` is rejected upfront by Cloud
    Build with `Permission 'iam.serviceAccounts.get' denied` (requires `projects/{PROJECT_ID}/...`).
  - **Workaround:** Omit `--build-service-account` and grant `roles/run.builder`,
    `roles/logging.logWriter`, and `roles/serviceusage.serviceUsageConsumer` to the default
    Compute Engine service account
    (`<PROJECT_NUMBER>-compute@developer.s3ns-system.iam.gserviceaccount.com`).

⇒ Cloud Run Functions and deploy-from-source work end to end on S3NS with Direct VPC Egress
(`--vpc-egress=all-traffic`) and the default Compute Engine build service account.

## Apigee X (`apigee.s3nsapis.fr`) provisions `CLOUD` organizations with `disableVpcPeering: true`

**2026-12-18, functional.** Probed on an S3NS project where `apigee` and `apigeeconnect`
appear in `gcloud services list --available` (not yet offered on all S3NS orgs and not yet
documented on `documentation.s3ns.fr`):

- **Discovery vs live reality:** 372 of 376 methods in S3NS `apigee v1` Discovery still carry
  the description *"method is not available in this (s3nsapis.fr) universe"*, yet the live
  service is active (`apigee.s3nsapis.fr` resolves to `177.222.84.179`; `GET /v1/organizations`
  returns `HTTP 200 {}`; `GET /v1/organizations/<project>` returns `HTTP 403 PERMISSION_DENIED`
  versus `HTTP 404` HTML on a fake control path).
- **Functional org lifecycle works end to end:** Enabling `apigee.googleapis.com` succeeded,
  and `POST /v1/organizations?parent=projects/<project>` with
  `{"analyticsRegion": "u-france-east1", "runtimeType": "CLOUD", "billingType": "EVALUATION", "disableVpcPeering": true}`
  (VPC-peering-less / PSC mode, since Private Services Access is unavailable on S3NS)
  completed (`state: FINISHED`, 100%, ~2m37s). `GET /v1/organizations/<project>` returned
  `HTTP 200` with generated `caCertificate`, and
  `DELETE /v1/organizations/<project>?retention=NO_RETENTION` completed cleanly (~1m16s).

⇒ Apigee X (`runtimeType: CLOUD`, `disableVpcPeering: true`) is functionally active in
`u-france-east1` on S3NS projects where `apigee` is offered, even while still undocumented
and marked unavailable in Discovery method descriptions.

## How to reproduce

```bash
# DNS: compare a real API host with a random control name
getent hosts run.s3nsapis.fr; getent hosts "zz$(date +%s).s3nsapis.fr" || echo NXDOMAIN

# Discovery document: compare method counts with public Google Cloud
curl -s 'https://storage.s3nsapis.fr/$discovery/rest?version=v1' | python3 -c \
  'import json,sys; d=json.load(sys.stdin); print(d["rootUrl"], len(json.dumps(d["resources"])))'

# Offered services for a project (re-capture: the list changes), and the org policy that could restrict them
gcloud services list --available --project=PROJECT --format='value(config.name)'
gcloud org-policies describe gcp.restrictServiceUsage --project=PROJECT --effective
```
