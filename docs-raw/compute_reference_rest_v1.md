# Compute Engine API

Source: https://berlin.devsitetest.how/compute/docs/reference/rest/v1
Last updated: 2026-10-28

Creates and runs virtual machines on Cloud Platform.

- [REST Resource: v1.acceleratorTypes](#v1.acceleratorTypes)

- [REST Resource: v1.addresses](#v1.addresses)

- [REST Resource: v1.advice](#v1.advice)

- [REST Resource: v1.autoscalers](#v1.autoscalers)

- [REST Resource: v1.backendBuckets](#v1.backendBuckets)

- [REST Resource: v1.backendServices](#v1.backendServices)

- [REST Resource: v1.crossSiteNetworks](#v1.crossSiteNetworks)

- [REST Resource: v1.diskTypes](#v1.diskTypes)

- [REST Resource: v1.disks](#v1.disks)

- [REST Resource: v1.externalVpnGateways](#v1.externalVpnGateways)

- [REST Resource: v1.firewallPolicies](#v1.firewallPolicies)

- [REST Resource: v1.firewalls](#v1.firewalls)

- [REST Resource: v1.forwardingRules](#v1.forwardingRules)

- [REST Resource: v1.futureReservations](#v1.futureReservations)

- [REST Resource: v1.globalAddresses](#v1.globalAddresses)

- [REST Resource: v1.globalForwardingRules](#v1.globalForwardingRules)

- [REST Resource: v1.globalFrontendSettings](#v1.globalFrontendSettings)

- [REST Resource: v1.globalNetworkEndpointGroups](#v1.globalNetworkEndpointGroups)

- [REST Resource: v1.globalOperations](#v1.globalOperations)

- [REST Resource: v1.globalOrganizationOperations](#v1.globalOrganizationOperations)

- [REST Resource: v1.globalPublicDelegatedPrefixes](#v1.globalPublicDelegatedPrefixes)

- [REST Resource: v1.globalVmExtensionPolicies](#v1.globalVmExtensionPolicies)

- [REST Resource: v1.healthChecks](#v1.healthChecks)

- [REST Resource: v1.hosts](#v1.hosts)

- [REST Resource: v1.httpHealthChecks](#v1.httpHealthChecks)

- [REST Resource: v1.httpsHealthChecks](#v1.httpsHealthChecks)

- [REST Resource: v1.imageFamilyViews](#v1.imageFamilyViews)

- [REST Resource: v1.imageViews](#v1.imageViews)

- [REST Resource: v1.images](#v1.images)

- [REST Resource: v1.instanceGroupManagerResizeRequests](#v1.instanceGroupManagerResizeRequests)

- [REST Resource: v1.instanceGroupManagers](#v1.instanceGroupManagers)

- [REST Resource: v1.instanceGroups](#v1.instanceGroups)

- [REST Resource: v1.instanceSettings](#v1.instanceSettings)

- [REST Resource: v1.instanceTemplates](#v1.instanceTemplates)

- [REST Resource: v1.instances](#v1.instances)

- [REST Resource: v1.instantSnapshotGroups](#v1.instantSnapshotGroups)

- [REST Resource: v1.instantSnapshots](#v1.instantSnapshots)

- [REST Resource: v1.interconnectAttachmentGroups](#v1.interconnectAttachmentGroups)

- [REST Resource: v1.interconnectAttachments](#v1.interconnectAttachments)

- [REST Resource: v1.interconnectGroups](#v1.interconnectGroups)

- [REST Resource: v1.interconnectLocations](#v1.interconnectLocations)

- [REST Resource: v1.interconnectRemoteLocations](#v1.interconnectRemoteLocations)

- [REST Resource: v1.interconnects](#v1.interconnects)

- [REST Resource: v1.licenseCodes](#v1.licenseCodes)

- [REST Resource: v1.licenses](#v1.licenses)

- [REST Resource: v1.machineImages](#v1.machineImages)

- [REST Resource: v1.machineTypes](#v1.machineTypes)

- [REST Resource: v1.managedRulesets](#v1.managedRulesets)

- [REST Resource: v1.networkAttachments](#v1.networkAttachments)

- [REST Resource: v1.networkEdgeSecurityServices](#v1.networkEdgeSecurityServices)

- [REST Resource: v1.networkEndpointGroups](#v1.networkEndpointGroups)

- [REST Resource: v1.networkFirewallPolicies](#v1.networkFirewallPolicies)

- [REST Resource: v1.networkProfiles](#v1.networkProfiles)

- [REST Resource: v1.networks](#v1.networks)

- [REST Resource: v1.nodeGroups](#v1.nodeGroups)

- [REST Resource: v1.nodeTemplates](#v1.nodeTemplates)

- [REST Resource: v1.nodeTypes](#v1.nodeTypes)

- [REST Resource: v1.organizationSecurityPolicies](#v1.organizationSecurityPolicies)

- [REST Resource: v1.packetMirrorings](#v1.packetMirrorings)

- [REST Resource: v1.previewFeatures](#v1.previewFeatures)

- [REST Resource: v1.projectViews](#v1.projectViews)

- [REST Resource: v1.projects](#v1.projects)

- [REST Resource: v1.publicAdvertisedPrefixes](#v1.publicAdvertisedPrefixes)

- [REST Resource: v1.publicDelegatedPrefixes](#v1.publicDelegatedPrefixes)

- [REST Resource: v1.regionAutoscalers](#v1.regionAutoscalers)

- [REST Resource: v1.regionBackendBuckets](#v1.regionBackendBuckets)

- [REST Resource: v1.regionBackendServices](#v1.regionBackendServices)

- [REST Resource: v1.regionCommitments](#v1.regionCommitments)

- [REST Resource: v1.regionCompositeHealthChecks](#v1.regionCompositeHealthChecks)

- [REST Resource: v1.regionDiskTypes](#v1.regionDiskTypes)

- [REST Resource: v1.regionDisks](#v1.regionDisks)

- [REST Resource: v1.regionHealthAggregationPolicies](#v1.regionHealthAggregationPolicies)

- [REST Resource: v1.regionHealthCheckServices](#v1.regionHealthCheckServices)

- [REST Resource: v1.regionHealthChecks](#v1.regionHealthChecks)

- [REST Resource: v1.regionHealthSources](#v1.regionHealthSources)

- [REST Resource: v1.regionInstanceGroupManagerResizeRequests](#v1.regionInstanceGroupManagerResizeRequests)

- [REST Resource: v1.regionInstanceGroupManagers](#v1.regionInstanceGroupManagers)

- [REST Resource: v1.regionInstanceGroups](#v1.regionInstanceGroups)

- [REST Resource: v1.regionInstanceTemplates](#v1.regionInstanceTemplates)

- [REST Resource: v1.regionInstances](#v1.regionInstances)

- [REST Resource: v1.regionInstantSnapshotGroups](#v1.regionInstantSnapshotGroups)

- [REST Resource: v1.regionInstantSnapshots](#v1.regionInstantSnapshots)

- [REST Resource: v1.regionNetworkEndpointGroups](#v1.regionNetworkEndpointGroups)

- [REST Resource: v1.regionNetworkFirewallPolicies](#v1.regionNetworkFirewallPolicies)

- [REST Resource: v1.regionNotificationEndpoints](#v1.regionNotificationEndpoints)

- [REST Resource: v1.regionOperations](#v1.regionOperations)

- [REST Resource: v1.regionSecurityPolicies](#v1.regionSecurityPolicies)

- [REST Resource: v1.regionSnapshotSettings](#v1.regionSnapshotSettings)

- [REST Resource: v1.regionSnapshots](#v1.regionSnapshots)

- [REST Resource: v1.regionSslCertificates](#v1.regionSslCertificates)

- [REST Resource: v1.regionSslPolicies](#v1.regionSslPolicies)

- [REST Resource: v1.regionTargetHttpProxies](#v1.regionTargetHttpProxies)

- [REST Resource: v1.regionTargetHttpsProxies](#v1.regionTargetHttpsProxies)

- [REST Resource: v1.regionTargetTcpProxies](#v1.regionTargetTcpProxies)

- [REST Resource: v1.regionUrlMaps](#v1.regionUrlMaps)

- [REST Resource: v1.regionZones](#v1.regionZones)

- [REST Resource: v1.regions](#v1.regions)

- [REST Resource: v1.reliabilityRisks](#v1.reliabilityRisks)

- [REST Resource: v1.reservationBlocks](#v1.reservationBlocks)

- [REST Resource: v1.reservationSlots](#v1.reservationSlots)

- [REST Resource: v1.reservationSubBlocks](#v1.reservationSubBlocks)

- [REST Resource: v1.reservations](#v1.reservations)

- [REST Resource: v1.resourcePolicies](#v1.resourcePolicies)

- [REST Resource: v1.rolloutPlans](#v1.rolloutPlans)

- [REST Resource: v1.rollouts](#v1.rollouts)

- [REST Resource: v1.routers](#v1.routers)

- [REST Resource: v1.routes](#v1.routes)

- [REST Resource: v1.securityPolicies](#v1.securityPolicies)

- [REST Resource: v1.serviceAttachments](#v1.serviceAttachments)

- [REST Resource: v1.snapshotSettings](#v1.snapshotSettings)

- [REST Resource: v1.snapshots](#v1.snapshots)

- [REST Resource: v1.sslCertificates](#v1.sslCertificates)

- [REST Resource: v1.sslPolicies](#v1.sslPolicies)

- [REST Resource: v1.storagePoolTypes](#v1.storagePoolTypes)

- [REST Resource: v1.storagePools](#v1.storagePools)

- [REST Resource: v1.subnetworks](#v1.subnetworks)

- [REST Resource: v1.targetGrpcProxies](#v1.targetGrpcProxies)

- [REST Resource: v1.targetHttpProxies](#v1.targetHttpProxies)

- [REST Resource: v1.targetHttpsProxies](#v1.targetHttpsProxies)

- [REST Resource: v1.targetInstances](#v1.targetInstances)

- [REST Resource: v1.targetPools](#v1.targetPools)

- [REST Resource: v1.targetSslProxies](#v1.targetSslProxies)

- [REST Resource: v1.targetTcpProxies](#v1.targetTcpProxies)

- [REST Resource: v1.targetVpnGateways](#v1.targetVpnGateways)

- [REST Resource: v1.urlMaps](#v1.urlMaps)

- [REST Resource: v1.vpnGateways](#v1.vpnGateways)

- [REST Resource: v1.vpnTunnels](#v1.vpnTunnels)

- [REST Resource: v1.wireGroups](#v1.wireGroups)

- [REST Resource: v1.zoneOperations](#v1.zoneOperations)

- [REST Resource: v1.zoneVmExtensionPolicies](#v1.zoneVmExtensionPolicies)

- [REST Resource: v1.zones](#v1.zones)

- [REST Resource: beta.acceleratorTypes](#beta.acceleratorTypes)

- [REST Resource: beta.addresses](#beta.addresses)

- [REST Resource: beta.advice](#beta.advice)

- [REST Resource: beta.autoscalers](#beta.autoscalers)

- [REST Resource: beta.backendBuckets](#beta.backendBuckets)

- [REST Resource: beta.backendServices](#beta.backendServices)

- [REST Resource: beta.crossSiteNetworks](#beta.crossSiteNetworks)

- [REST Resource: beta.dhcpOptionsConfigs](#beta.dhcpOptionsConfigs)

- [REST Resource: beta.diskSettings](#beta.diskSettings)

- [REST Resource: beta.diskTypes](#beta.diskTypes)

- [REST Resource: beta.disks](#beta.disks)

- [REST Resource: beta.externalVpnGateways](#beta.externalVpnGateways)

- [REST Resource: beta.firewallPolicies](#beta.firewallPolicies)

- [REST Resource: beta.firewalls](#beta.firewalls)

- [REST Resource: beta.forwardingRules](#beta.forwardingRules)

- [REST Resource: beta.futureReservations](#beta.futureReservations)

- [REST Resource: beta.globalAddresses](#beta.globalAddresses)

- [REST Resource: beta.globalForwardingRules](#beta.globalForwardingRules)

- [REST Resource: beta.globalFrontendSettings](#beta.globalFrontendSettings)

- [REST Resource: beta.globalNetworkEndpointGroups](#beta.globalNetworkEndpointGroups)

- [REST Resource: beta.globalOperations](#beta.globalOperations)

- [REST Resource: beta.globalOrganizationOperations](#beta.globalOrganizationOperations)

- [REST Resource: beta.globalPublicDelegatedPrefixes](#beta.globalPublicDelegatedPrefixes)

- [REST Resource: beta.globalVmExtensionPolicies](#beta.globalVmExtensionPolicies)

- [REST Resource: beta.healthChecks](#beta.healthChecks)

- [REST Resource: beta.hosts](#beta.hosts)

- [REST Resource: beta.httpHealthChecks](#beta.httpHealthChecks)

- [REST Resource: beta.httpsHealthChecks](#beta.httpsHealthChecks)

- [REST Resource: beta.imageFamilyViews](#beta.imageFamilyViews)

- [REST Resource: beta.imageViews](#beta.imageViews)

- [REST Resource: beta.images](#beta.images)

- [REST Resource: beta.instanceGroupManagerResizeRequests](#beta.instanceGroupManagerResizeRequests)

- [REST Resource: beta.instanceGroupManagers](#beta.instanceGroupManagers)

- [REST Resource: beta.instanceGroups](#beta.instanceGroups)

- [REST Resource: beta.instanceSettings](#beta.instanceSettings)

- [REST Resource: beta.instanceTemplates](#beta.instanceTemplates)

- [REST Resource: beta.instances](#beta.instances)

- [REST Resource: beta.instantSnapshotGroups](#beta.instantSnapshotGroups)

- [REST Resource: beta.instantSnapshots](#beta.instantSnapshots)

- [REST Resource: beta.interconnectAttachmentGroups](#beta.interconnectAttachmentGroups)

- [REST Resource: beta.interconnectAttachments](#beta.interconnectAttachments)

- [REST Resource: beta.interconnectGroups](#beta.interconnectGroups)

- [REST Resource: beta.interconnectLocations](#beta.interconnectLocations)

- [REST Resource: beta.interconnectRemoteLocations](#beta.interconnectRemoteLocations)

- [REST Resource: beta.interconnects](#beta.interconnects)

- [REST Resource: beta.licenseCodes](#beta.licenseCodes)

- [REST Resource: beta.licenses](#beta.licenses)

- [REST Resource: beta.machineImages](#beta.machineImages)

- [REST Resource: beta.machineTypes](#beta.machineTypes)

- [REST Resource: beta.managedRulesets](#beta.managedRulesets)

- [REST Resource: beta.networkAttachments](#beta.networkAttachments)

- [REST Resource: beta.networkEdgeSecurityServices](#beta.networkEdgeSecurityServices)

- [REST Resource: beta.networkEndpointGroups](#beta.networkEndpointGroups)

- [REST Resource: beta.networkFirewallPolicies](#beta.networkFirewallPolicies)

- [REST Resource: beta.networkProfiles](#beta.networkProfiles)

- [REST Resource: beta.networks](#beta.networks)

- [REST Resource: beta.nodeGroups](#beta.nodeGroups)

- [REST Resource: beta.nodeTemplates](#beta.nodeTemplates)

- [REST Resource: beta.nodeTypes](#beta.nodeTypes)

- [REST Resource: beta.organizationRolloutPlans](#beta.organizationRolloutPlans)

- [REST Resource: beta.organizationRollouts](#beta.organizationRollouts)

- [REST Resource: beta.organizationSecurityPolicies](#beta.organizationSecurityPolicies)

- [REST Resource: beta.organizationSnapshotRecycleBinPolicy](#beta.organizationSnapshotRecycleBinPolicy)

- [REST Resource: beta.packetMirrorings](#beta.packetMirrorings)

- [REST Resource: beta.previewFeatures](#beta.previewFeatures)

- [REST Resource: beta.projectViews](#beta.projectViews)

- [REST Resource: beta.projects](#beta.projects)

- [REST Resource: beta.publicAdvertisedPrefixes](#beta.publicAdvertisedPrefixes)

- [REST Resource: beta.publicDelegatedPrefixes](#beta.publicDelegatedPrefixes)

- [REST Resource: beta.recoverableSnapshots](#beta.recoverableSnapshots)

- [REST Resource: beta.regionAutoscalers](#beta.regionAutoscalers)

- [REST Resource: beta.regionBackendBuckets](#beta.regionBackendBuckets)

- [REST Resource: beta.regionBackendServices](#beta.regionBackendServices)

- [REST Resource: beta.regionCommitments](#beta.regionCommitments)

- [REST Resource: beta.regionCompositeHealthChecks](#beta.regionCompositeHealthChecks)

- [REST Resource: beta.regionDiskSettings](#beta.regionDiskSettings)

- [REST Resource: beta.regionDiskTypes](#beta.regionDiskTypes)

- [REST Resource: beta.regionDisks](#beta.regionDisks)

- [REST Resource: beta.regionHealthAggregationPolicies](#beta.regionHealthAggregationPolicies)

- [REST Resource: beta.regionHealthCheckServices](#beta.regionHealthCheckServices)

- [REST Resource: beta.regionHealthChecks](#beta.regionHealthChecks)

- [REST Resource: beta.regionHealthSources](#beta.regionHealthSources)

- [REST Resource: beta.regionInstanceGroupManagerResizeRequests](#beta.regionInstanceGroupManagerResizeRequests)

- [REST Resource: beta.regionInstanceGroupManagers](#beta.regionInstanceGroupManagers)

- [REST Resource: beta.regionInstanceGroups](#beta.regionInstanceGroups)

- [REST Resource: beta.regionInstanceTemplates](#beta.regionInstanceTemplates)

- [REST Resource: beta.regionInstances](#beta.regionInstances)

- [REST Resource: beta.regionInstantSnapshotGroups](#beta.regionInstantSnapshotGroups)

- [REST Resource: beta.regionInstantSnapshots](#beta.regionInstantSnapshots)

- [REST Resource: beta.regionMultiMigMembers](#beta.regionMultiMigMembers)

- [REST Resource: beta.regionMultiMigs](#beta.regionMultiMigs)

- [REST Resource: beta.regionNetworkEndpointGroups](#beta.regionNetworkEndpointGroups)

- [REST Resource: beta.regionNetworkFirewallPolicies](#beta.regionNetworkFirewallPolicies)

- [REST Resource: beta.regionNetworkPolicies](#beta.regionNetworkPolicies)

- [REST Resource: beta.regionNotificationEndpoints](#beta.regionNotificationEndpoints)

- [REST Resource: beta.regionOperations](#beta.regionOperations)

- [REST Resource: beta.regionSecurityPolicies](#beta.regionSecurityPolicies)

- [REST Resource: beta.regionSnapshotSettings](#beta.regionSnapshotSettings)

- [REST Resource: beta.regionSnapshots](#beta.regionSnapshots)

- [REST Resource: beta.regionSslCertificates](#beta.regionSslCertificates)

- [REST Resource: beta.regionSslPolicies](#beta.regionSslPolicies)

- [REST Resource: beta.regionTargetHttpProxies](#beta.regionTargetHttpProxies)

- [REST Resource: beta.regionTargetHttpsProxies](#beta.regionTargetHttpsProxies)

- [REST Resource: beta.regionTargetTcpProxies](#beta.regionTargetTcpProxies)

- [REST Resource: beta.regionUrlMaps](#beta.regionUrlMaps)

- [REST Resource: beta.regionZones](#beta.regionZones)

- [REST Resource: beta.regions](#beta.regions)

- [REST Resource: beta.reliabilityRisks](#beta.reliabilityRisks)

- [REST Resource: beta.reservationBlocks](#beta.reservationBlocks)

- [REST Resource: beta.reservationSlots](#beta.reservationSlots)

- [REST Resource: beta.reservationSubBlocks](#beta.reservationSubBlocks)

- [REST Resource: beta.reservations](#beta.reservations)

- [REST Resource: beta.resourcePolicies](#beta.resourcePolicies)

- [REST Resource: beta.rolloutPlans](#beta.rolloutPlans)

- [REST Resource: beta.rollouts](#beta.rollouts)

- [REST Resource: beta.routers](#beta.routers)

- [REST Resource: beta.routes](#beta.routes)

- [REST Resource: beta.securityPolicies](#beta.securityPolicies)

- [REST Resource: beta.serviceAttachments](#beta.serviceAttachments)

- [REST Resource: beta.snapshotGroups](#beta.snapshotGroups)

- [REST Resource: beta.snapshotRecycleBinPolicy](#beta.snapshotRecycleBinPolicy)

- [REST Resource: beta.snapshotSettings](#beta.snapshotSettings)

- [REST Resource: beta.snapshots](#beta.snapshots)

- [REST Resource: beta.sslCertificates](#beta.sslCertificates)

- [REST Resource: beta.sslPolicies](#beta.sslPolicies)

- [REST Resource: beta.storagePoolTypes](#beta.storagePoolTypes)

- [REST Resource: beta.storagePools](#beta.storagePools)

- [REST Resource: beta.subnetworks](#beta.subnetworks)

- [REST Resource: beta.targetGrpcProxies](#beta.targetGrpcProxies)

- [REST Resource: beta.targetHttpProxies](#beta.targetHttpProxies)

- [REST Resource: beta.targetHttpsProxies](#beta.targetHttpsProxies)

- [REST Resource: beta.targetInstances](#beta.targetInstances)

- [REST Resource: beta.targetPools](#beta.targetPools)

- [REST Resource: beta.targetSslProxies](#beta.targetSslProxies)

- [REST Resource: beta.targetTcpProxies](#beta.targetTcpProxies)

- [REST Resource: beta.targetVpnGateways](#beta.targetVpnGateways)

- [REST Resource: beta.urlMaps](#beta.urlMaps)

- [REST Resource: beta.vpnGateways](#beta.vpnGateways)

- [REST Resource: beta.vpnTunnels](#beta.vpnTunnels)

- [REST Resource: beta.wireGroups](#beta.wireGroups)

- [REST Resource: beta.zoneOperations](#beta.zoneOperations)

- [REST Resource: beta.zoneVmExtensionPolicies](#beta.zoneVmExtensionPolicies)

- [REST Resource: beta.zones](#beta.zones)

## Service: compute.googleapis.com

To call this service, we recommend that you use the Google-provided [client libraries](https://berlin.devsitetest.how/apis/docs/client-libraries-explained). If your application needs to use your own libraries to call this service, use the following information when you make the API requests.

### Discovery document

A [Discovery Document](https://apis-berlin-build0.goog/discovery/v1/reference/apis) is a machine-readable specification for describing and consuming REST APIs. It is used to build client libraries, IDE plugins, and other tools that interact with Google APIs. One service may provide multiple discovery documents. This service provides the following discovery documents:

- [https://compute.apis-berlin-build0.goog/$discovery/rest?version=v1](https://compute.apis-berlin-build0.goog/$discovery/rest?version=v1)

- [https://compute.apis-berlin-build0.goog/$discovery/rest?version=beta](https://compute.apis-berlin-build0.goog/$discovery/rest?version=beta)

### Service endpoint

A [service endpoint](https://berlin.devsitetest.how/apis/design/glossary#api_service_endpoint) is a base URL that specifies the network address of an API service. One service might have multiple service endpoints. This service has the following service endpoint and all URIs below are relative to this service endpoint:

- `https://compute.apis-berlin-build0.goog`

### Regional service endpoint

A regional service endpoint is a base URL that specifies the network address of an API service in a single region. A service that is available in multiple regions might have multiple regional endpoints. Select a location to see its regional service endpoint for this service. global

- `https://compute.apis-berlin-build0.goog`

## REST Resource: [v1.acceleratorTypes](/compute/docs/reference/rest/v1/acceleratorTypes)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/acceleratorTypes` Retrieves an aggregated list of accelerator types. |
| `get` | `GET /compute/v1/projects/{project}/zones/{zone}/acceleratorTypes/{acceleratorType}` Returns the specified accelerator type. |
| `list` | `GET /compute/v1/projects/{project}/zones/{zone}/acceleratorTypes` Retrieves a list of accelerator types that are available to the specified project. |

## REST Resource: [v1.addresses](/compute/docs/reference/rest/v1/addresses)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.v1.RegionAddressesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.RegionAddressesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionAddressesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionAddressesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionAddressesService.List` is not available in Google Cloud Dedicated in Germany. |
| `move` | The method `compute.v1.RegionAddressesService.Move` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.v1.RegionAddressesService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.RegionAddressesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.advice](/compute/docs/reference/rest/v1/advice)

| Methods | |
| --- | --- |
| `calendarMode` | The method `compute.v1.AdviceService.CalendarMode` is not available in Google Cloud Dedicated in Germany. |
| `capacity` | The method `compute.v1.AdviceService.Capacity` is not available in Google Cloud Dedicated in Germany. |
| `capacityHistory` | The method `compute.v1.AdviceService.CapacityHistory` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.autoscalers](/compute/docs/reference/rest/v1/autoscalers)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/autoscalers` Retrieves an aggregated list of autoscalers. |
| `delete` | `DELETE /compute/v1/projects/{project}/zones/{zone}/autoscalers/{autoscaler}` Deletes the specified autoscaler. |
| `get` | `GET /compute/v1/projects/{project}/zones/{zone}/autoscalers/{autoscaler}` Returns the specified autoscaler resource. |
| `insert` | `POST /compute/v1/projects/{project}/zones/{zone}/autoscalers` Creates an autoscaler in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/zones/{zone}/autoscalers` Retrieves a list of autoscalers contained within the specified zone. |
| `patch` | `PATCH /compute/v1/projects/{project}/zones/{zone}/autoscalers` Updates an autoscaler in the specified project using the data included in the request. |
| `update` | `PUT /compute/v1/projects/{project}/zones/{zone}/autoscalers` Updates an autoscaler in the specified project using the data included in the request. |
| `testIamPermissions` | The method `compute.v1.AutoscalersService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.backendBuckets](/compute/docs/reference/rest/v1/backendBuckets)

| Methods | |
| --- | --- |
| `addSignedUrlKey` | `POST /compute/v1/projects/{project}/global/backendBuckets/{backendBucket}/addSignedUrlKey` Adds a key for validating requests with signed URLs for this backend bucket. |
| `delete` | `DELETE /compute/v1/projects/{project}/global/backendBuckets/{backendBucket}` Deletes the specified BackendBucket resource. |
| `deleteSignedUrlKey` | `POST /compute/v1/projects/{project}/global/backendBuckets/{backendBucket}/deleteSignedUrlKey` Deletes a key for validating requests with signed URLs for this backend bucket. |
| `get` | `GET /compute/v1/projects/{project}/global/backendBuckets/{backendBucket}` Returns the specified BackendBucket resource. |
| `insert` | `POST /compute/v1/projects/{project}/global/backendBuckets` Creates a BackendBucket resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/backendBuckets` Retrieves the list of BackendBucket resources available to the specified project. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/backendBuckets/{backendBucket}` Updates the specified BackendBucket resource with the data included in the request. |
| `update` | `PUT /compute/v1/projects/{project}/global/backendBuckets/{backendBucket}` Updates the specified BackendBucket resource with the data included in the request. |
| `aggregatedList` | The method `compute.v1.BackendBucketsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.BackendBucketsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `listUsable` | The method `compute.v1.BackendBucketsService.ListUsable` is not available in Google Cloud Dedicated in Germany. |
| `setEdgeSecurityPolicy` | The method `compute.v1.BackendBucketsService.SetEdgeSecurityPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.BackendBucketsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.BackendBucketsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.backendServices](/compute/docs/reference/rest/v1/backendServices)

| Methods | |
| --- | --- |
| `addSignedUrlKey` | `POST /compute/v1/projects/{project}/global/backendServices/{backendService}/addSignedUrlKey` Adds a key for validating requests with signed URLs for this backend service. |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/backendServices` Retrieves the list of all BackendService resources, regional and global, available to the specified project. |
| `delete` | `DELETE /compute/v1/projects/{project}/global/backendServices/{backendService}` Deletes the specified BackendService resource. |
| `deleteSignedUrlKey` | `POST /compute/v1/projects/{project}/global/backendServices/{backendService}/deleteSignedUrlKey` Deletes a key for validating requests with signed URLs for this backend service. |
| `get` | `GET /compute/v1/projects/{project}/global/backendServices/{backendService}` Returns the specified BackendService resource. |
| `getHealth` | `POST /compute/v1/projects/{project}/global/backendServices/{backendService}/getHealth` Gets the most recent health check results for this BackendService. |
| `insert` | `POST /compute/v1/projects/{project}/global/backendServices` Creates a BackendService resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/backendServices` Retrieves the list of BackendService resources available to the specified project. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/backendServices/{backendService}` Patches the specified BackendService resource with the data included in the request. |
| `setSecurityPolicy` | `POST /compute/v1/projects/{project}/global/backendServices/{backendService}/setSecurityPolicy` Sets the Google Cloud Dedicated Armor security policy for the specified backend service. |
| `update` | `PUT /compute/v1/projects/{project}/global/backendServices/{backendService}` Updates the specified BackendService resource with the data included in the request. |
| `getEffectiveSecurityPolicies` | The method `compute.v1.BackendServicesService.GetEffectiveSecurityPolicies` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.BackendServicesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `listUsable` | The method `compute.v1.BackendServicesService.ListUsable` is not available in Google Cloud Dedicated in Germany. |
| `setEdgeSecurityPolicy` | The method `compute.v1.BackendServicesService.SetEdgeSecurityPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.BackendServicesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.BackendServicesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.crossSiteNetworks](/compute/docs/reference/rest/v1/crossSiteNetworks)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.CrossSiteNetworksService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.CrossSiteNetworksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.CrossSiteNetworksService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.CrossSiteNetworksService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.CrossSiteNetworksService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.diskTypes](/compute/docs/reference/rest/v1/diskTypes)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/diskTypes` Retrieves an aggregated list of disk types. |
| `get` | `GET /compute/v1/projects/{project}/zones/{zone}/diskTypes/{diskType}` Returns the specified disk type. |
| `list` | `GET /compute/v1/projects/{project}/zones/{zone}/diskTypes` Retrieves a list of disk types available to the specified project. |

## REST Resource: [v1.disks](/compute/docs/reference/rest/v1/disks)

| Methods | |
| --- | --- |
| `addResourcePolicies` | `POST /compute/v1/projects/{project}/zones/{zone}/disks/{disk}/addResourcePolicies` Adds existing resource policies to a disk. |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/disks` Retrieves an aggregated list of persistent disks. |
| `createSnapshot` | `POST /compute/v1/projects/{project}/zones/{zone}/disks/{disk}/createSnapshot` Creates a snapshot of a specified persistent disk. |
| `delete` | `DELETE /compute/v1/projects/{project}/zones/{zone}/disks/{disk}` Deletes the specified persistent disk. |
| `get` | `GET /compute/v1/projects/{project}/zones/{zone}/disks/{disk}` Returns the specified persistent disk. |
| `insert` | `POST /compute/v1/projects/{project}/zones/{zone}/disks` Creates a persistent disk in the specified project using the data in the request. |
| `list` | `GET /compute/v1/projects/{project}/zones/{zone}/disks` Retrieves a list of persistent disks contained within the specified zone. |
| `removeResourcePolicies` | `POST /compute/v1/projects/{project}/zones/{zone}/disks/{disk}/removeResourcePolicies` Removes resource policies from a disk. |
| `resize` | `POST /compute/v1/projects/{project}/zones/{zone}/disks/{disk}/resize` Resizes the specified persistent disk. |
| `setLabels` | `POST /compute/v1/projects/{project}/zones/{zone}/disks/{resource}/setLabels` Sets the labels on a disk. |
| `bulkInsert` | The method `compute.v1.DisksService.BulkInsert` is not available in Google Cloud Dedicated in Germany. |
| `bulkSetLabels` | The method `compute.v1.DisksService.BulkSetLabels` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.DisksService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.DisksService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `startAsyncReplication` | The method `compute.v1.DisksService.StartAsyncReplication` is not available in Google Cloud Dedicated in Germany. |
| `stopAsyncReplication` | The method `compute.v1.DisksService.StopAsyncReplication` is not available in Google Cloud Dedicated in Germany. |
| `stopGroupAsyncReplication` | The method `compute.v1.DisksService.StopGroupAsyncReplication` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.DisksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.v1.DisksService.Update` is not available in Google Cloud Dedicated in Germany. |
| `updateKmsKey` | The method `compute.v1.DisksService.UpdateKmsKey` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.externalVpnGateways](/compute/docs/reference/rest/v1/externalVpnGateways)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/externalVpnGateways/{externalVpnGateway}` Deletes the specified externalVpnGateway. |
| `get` | `GET /compute/v1/projects/{project}/global/externalVpnGateways/{externalVpnGateway}` Returns the specified externalVpnGateway. |
| `insert` | `POST /compute/v1/projects/{project}/global/externalVpnGateways` Creates a ExternalVpnGateway in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/externalVpnGateways` Retrieves the list of ExternalVpnGateway available to the specified project. |
| `setLabels` | `POST /compute/v1/projects/{project}/global/externalVpnGateways/{resource}/setLabels` Sets the labels on an ExternalVpnGateway. |
| `testIamPermissions` | The method `compute.v1.ExternalVpnGatewaysService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.firewallPolicies](/compute/docs/reference/rest/v1/firewallPolicies)

| Methods | |
| --- | --- |
| `addAssociation` | `POST /compute/v1/locations/global/{firewallPolicy=firewallPolicies/*}/addAssociation` Inserts an association for the specified firewall policy. |
| `addRule` | `POST /compute/v1/locations/global/{firewallPolicy=firewallPolicies/*}/addRule` Inserts a rule into a firewall policy. |
| `cloneRules` | `POST /compute/v1/locations/global/{firewallPolicy=firewallPolicies/*}/cloneRules` Copies rules to the specified firewall policy. |
| `delete` | `DELETE /compute/v1/locations/global/{firewallPolicy=firewallPolicies/*}` Deletes the specified policy. |
| `get` | `GET /compute/v1/locations/global/{firewallPolicy=firewallPolicies/*}` Returns the specified firewall policy. |
| `getAssociation` | `GET /compute/v1/locations/global/{firewallPolicy=firewallPolicies/*}/getAssociation` Gets an association with the specified name. |
| `getRule` | `GET /compute/v1/locations/global/{firewallPolicy=firewallPolicies/*}/getRule` Gets a rule of the specified priority. |
| `insert` | `POST /compute/v1/locations/global/firewallPolicies` Creates a new policy in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/locations/global/firewallPolicies` Lists all the policies that have been configured for the specified folder or organization. |
| `listAssociations` | `GET /compute/v1/locations/global/firewallPolicies/listAssociations` Lists associations of a specified target, i.e., organization or folder. |
| `move` | `POST /compute/v1/locations/global/{firewallPolicy=firewallPolicies/*}/move` Moves the specified firewall policy. |
| `patch` | `PATCH /compute/v1/locations/global/{firewallPolicy=firewallPolicies/*}` Patches the specified policy with the data included in the request. |
| `patchRule` | `POST /compute/v1/locations/global/{firewallPolicy=firewallPolicies/*}/patchRule` Patches a rule of the specified priority. |
| `removeAssociation` | `POST /compute/v1/locations/global/{firewallPolicy=firewallPolicies/*}/removeAssociation` Removes an association for the specified firewall policy. |
| `removeRule` | `POST /compute/v1/locations/global/{firewallPolicy=firewallPolicies/*}/removeRule` Deletes a rule of the specified priority. |
| `getIamPolicy` | The method `compute.v1.FirewallPoliciesService.GetOrganizationPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.FirewallPoliciesService.SetOrganizationPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.FirewallPoliciesService.TestOrganizationPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.firewalls](/compute/docs/reference/rest/v1/firewalls)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/firewalls/{firewall}` Deletes the specified firewall. |
| `get` | `GET /compute/v1/projects/{project}/global/firewalls/{firewall}` Returns the specified firewall. |
| `insert` | `POST /compute/v1/projects/{project}/global/firewalls` Creates a firewall rule in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/firewalls` Retrieves the list of firewall rules available to the specified project. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/firewalls/{firewall}` Updates the specified firewall rule with the data included in the request. |
| `update` | `PUT /compute/v1/projects/{project}/global/firewalls/{firewall}` Updates the specified firewall rule with the data included in the request. |
| `testIamPermissions` | The method `compute.v1.FirewallsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.forwardingRules](/compute/docs/reference/rest/v1/forwardingRules)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.v1.RegionForwardingRulesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.RegionForwardingRulesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionForwardingRulesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionForwardingRulesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionForwardingRulesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.RegionForwardingRulesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.v1.RegionForwardingRulesService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `setTarget` | The method `compute.v1.RegionForwardingRulesService.SetTarget` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.futureReservations](/compute/docs/reference/rest/v1/futureReservations)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.v1.FutureReservationsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `cancel` | The method `compute.v1.FutureReservationsService.Cancel` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.FutureReservationsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.FutureReservationsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.FutureReservationsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.FutureReservationsService.List` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.v1.FutureReservationsService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.globalAddresses](/compute/docs/reference/rest/v1/globalAddresses)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/addresses/{address}` Deletes the specified address resource. |
| `get` | `GET /compute/v1/projects/{project}/global/addresses/{address}` Returns the specified address resource. |
| `insert` | `POST /compute/v1/projects/{project}/global/addresses` Creates an address resource in the specified project by using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/addresses` Retrieves a list of global addresses. |
| `move` | The method `compute.v1.GlobalAddressesService.Move` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.v1.GlobalAddressesService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.GlobalAddressesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.globalForwardingRules](/compute/docs/reference/rest/v1/globalForwardingRules)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/forwardingRules/{forwardingRule}` Deletes the specified GlobalForwardingRule resource. |
| `get` | `GET /compute/v1/projects/{project}/global/forwardingRules/{forwardingRule}` Returns the specified GlobalForwardingRule resource. |
| `insert` | `POST /compute/v1/projects/{project}/global/forwardingRules` Creates a GlobalForwardingRule resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/forwardingRules` Retrieves a list of GlobalForwardingRule resources available to the specified project. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/forwardingRules/{forwardingRule}` Updates the specified forwarding rule with the data included in the request. |
| `setLabels` | `POST /compute/v1/projects/{project}/global/forwardingRules/{resource}/setLabels` Sets the labels on the specified resource. |
| `setTarget` | `POST /compute/v1/projects/{project}/global/forwardingRules/{forwardingRule}/setTarget` Changes target URL for the GlobalForwardingRule resource. |

## REST Resource: [v1.globalFrontendSettings](/compute/docs/reference/rest/v1/globalFrontendSettings)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.GlobalFrontendSettingsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.GlobalFrontendSettingsService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.globalNetworkEndpointGroups](/compute/docs/reference/rest/v1/globalNetworkEndpointGroups)

| Methods | |
| --- | --- |
| `attachNetworkEndpoints` | `POST /compute/v1/projects/{project}/global/networkEndpointGroups/{networkEndpointGroup}/attachNetworkEndpoints` Attach a network endpoint to the specified network endpoint group. |
| `delete` | `DELETE /compute/v1/projects/{project}/global/networkEndpointGroups/{networkEndpointGroup}` Deletes the specified network endpoint group.Note that the NEG cannot be deleted if there are backend services referencing it. |
| `detachNetworkEndpoints` | `POST /compute/v1/projects/{project}/global/networkEndpointGroups/{networkEndpointGroup}/detachNetworkEndpoints` Detach the network endpoint from the specified network endpoint group. |
| `get` | `GET /compute/v1/projects/{project}/global/networkEndpointGroups/{networkEndpointGroup}` Returns the specified network endpoint group. |
| `insert` | `POST /compute/v1/projects/{project}/global/networkEndpointGroups` Creates a network endpoint group in the specified project using the parameters that are included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/networkEndpointGroups` Retrieves the list of network endpoint groups that are located in the specified project. |
| `listNetworkEndpoints` | `POST /compute/v1/projects/{project}/global/networkEndpointGroups/{networkEndpointGroup}/listNetworkEndpoints` Lists the network endpoints in the specified network endpoint group. |

## REST Resource: [v1.globalOperations](/compute/docs/reference/rest/v1/globalOperations)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/operations` Retrieves an aggregated list of all operations. |
| `delete` | `DELETE /compute/v1/projects/{project}/global/operations/{operation}` Deletes the specified Operations resource. |
| `get` | `GET /compute/v1/projects/{project}/global/operations/{operation}` Retrieves the specified Operations resource. |
| `list` | `GET /compute/v1/projects/{project}/global/operations` Retrieves a list of Operation resources contained within the specified project. |
| `wait` | `POST /compute/v1/projects/{project}/global/operations/{operation}/wait` Waits for the specified Operation resource to return as `DONE` or for the request to approach the 2 minute deadline, and retrieves the specified Operation resource. |

## REST Resource: [v1.globalOrganizationOperations](/compute/docs/reference/rest/v1/globalOrganizationOperations)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/locations/global/operations/{operation}` Deletes the specified Operations resource. |
| `get` | `GET /compute/v1/locations/global/operations/{operation}` Retrieves the specified Operations resource. |
| `list` | `GET /compute/v1/locations/global/operations` Retrieves a list of Operation resources contained within the specified organization. |

## REST Resource: [v1.globalPublicDelegatedPrefixes](/compute/docs/reference/rest/v1/globalPublicDelegatedPrefixes)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/publicDelegatedPrefixes/{publicDelegatedPrefix}` Deletes the specified global PublicDelegatedPrefix. |
| `get` | `GET /compute/v1/projects/{project}/global/publicDelegatedPrefixes/{publicDelegatedPrefix}` Returns the specified global PublicDelegatedPrefix resource. |
| `insert` | `POST /compute/v1/projects/{project}/global/publicDelegatedPrefixes` Creates a global PublicDelegatedPrefix in the specified project using the parameters that are included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/publicDelegatedPrefixes` Lists the global PublicDelegatedPrefixes for a project. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/publicDelegatedPrefixes/{publicDelegatedPrefix}` Patches the specified global PublicDelegatedPrefix resource with the data included in the request. |

## REST Resource: [v1.globalVmExtensionPolicies](/compute/docs/reference/rest/v1/globalVmExtensionPolicies)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.v1.GlobalVmExtensionPoliciesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.GlobalVmExtensionPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.GlobalVmExtensionPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.GlobalVmExtensionPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.GlobalVmExtensionPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.v1.GlobalVmExtensionPoliciesService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.healthChecks](/compute/docs/reference/rest/v1/healthChecks)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/healthChecks` Retrieves the list of all HealthCheck resources, regional and global, available to the specified project. |
| `delete` | `DELETE /compute/v1/projects/{project}/global/healthChecks/{healthCheck}` Deletes the specified HealthCheck resource. |
| `get` | `GET /compute/v1/projects/{project}/global/healthChecks/{healthCheck}` Returns the specified HealthCheck resource. |
| `insert` | `POST /compute/v1/projects/{project}/global/healthChecks` Creates a HealthCheck resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/healthChecks` Retrieves the list of HealthCheck resources available to the specified project. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/healthChecks/{healthCheck}` Updates a HealthCheck resource in the specified project using the data included in the request. |
| `update` | `PUT /compute/v1/projects/{project}/global/healthChecks/{healthCheck}` Updates a HealthCheck resource in the specified project using the data included in the request. |
| `testIamPermissions` | The method `compute.v1.HealthChecksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.hosts](/compute/docs/reference/rest/v1/hosts)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.HostsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getVersion` | The method `compute.v1.HostsService.GetVersion` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.HostsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.httpHealthChecks](/compute/docs/reference/rest/v1/httpHealthChecks)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.HttpHealthChecksService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.HttpHealthChecksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.HttpHealthChecksService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.HttpHealthChecksService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.HttpHealthChecksService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.HttpHealthChecksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.v1.HttpHealthChecksService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.httpsHealthChecks](/compute/docs/reference/rest/v1/httpsHealthChecks)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.HttpsHealthChecksService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.HttpsHealthChecksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.HttpsHealthChecksService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.HttpsHealthChecksService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.HttpsHealthChecksService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.HttpsHealthChecksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.v1.HttpsHealthChecksService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.imageFamilyViews](/compute/docs/reference/rest/v1/imageFamilyViews)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.ImageFamilyViewsService.Get` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.imageViews](/compute/docs/reference/rest/v1/imageViews)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.ImageViewsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.ImageViewsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.images](/compute/docs/reference/rest/v1/images)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/images/{image}` Deletes the specified image. |
| `deprecate` | `POST /compute/v1/projects/{project}/global/images/{image}/deprecate` Sets the deprecation status of an image. |
| `get` | `GET /compute/v1/projects/{project}/global/images/{image}` Returns the specified image. |
| `getFromFamily` | `GET /compute/v1/projects/{project}/global/images/family/{family}` Returns the latest image that is part of an image family and is not deprecated. |
| `insert` | `POST /compute/v1/projects/{project}/global/images` Creates an image in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/images` Retrieves the list of [custom images](/compute/docs/images) available to the specified project. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/images/{image}` Patches the specified image with the data included in the request. |
| `setLabels` | `POST /compute/v1/projects/{project}/global/images/{resource}/setLabels` Sets the labels on an image. |
| `getIamPolicy` | The method `compute.v1.ImagesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.ImagesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.ImagesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.instanceGroupManagerResizeRequests](/compute/docs/reference/rest/v1/instanceGroupManagerResizeRequests)

| Methods | |
| --- | --- |
| `cancel` | The method `compute.v1.InstanceGroupManagerResizeRequestsService.Cancel` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.InstanceGroupManagerResizeRequestsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.InstanceGroupManagerResizeRequestsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.InstanceGroupManagerResizeRequestsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.InstanceGroupManagerResizeRequestsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.instanceGroupManagers](/compute/docs/reference/rest/v1/instanceGroupManagers)

| Methods | |
| --- | --- |
| `abandonInstances` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}/abandonInstances` Flags the specified instances to be removed from the managed instance group. |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/instanceGroupManagers` Retrieves the list of managed instance groups and groups them by zone. |
| `applyUpdatesToInstances` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}/applyUpdatesToInstances` Applies changes to selected instances on the managed instance group. |
| `createInstances` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}/createInstances` Creates instances with per-instance configurations in this managed instance group. |
| `delete` | `DELETE /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}` Deletes the specified managed instance group and all of the instances in that group. |
| `deleteInstances` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}/deleteInstances` Flags the specified instances in the managed instance group for immediate deletion. |
| `deletePerInstanceConfigs` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}/deletePerInstanceConfigs` Deletes selected per-instance configurations for the managed instance group. |
| `get` | `GET /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}` Returns all of the details about the specified managed instance group. |
| `insert` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers` Creates a managed instance group using the information that you specify in the request. |
| `list` | `GET /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers` Retrieves a list of managed instance groups that are contained within the specified project and zone. |
| `listErrors` | `GET /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}/listErrors` Lists all errors thrown by actions on instances for a given managed instance group. |
| `listManagedInstances` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}/listManagedInstances` Lists all of the instances in the managed instance group. |
| `listPerInstanceConfigs` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}/listPerInstanceConfigs` Lists all of the per-instance configurations defined for the managed instance group. |
| `patch` | `PATCH /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}` Updates a managed instance group using the information that you specify in the request. |
| `patchPerInstanceConfigs` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}/patchPerInstanceConfigs` Inserts or patches per-instance configurations for the managed instance group. |
| `recreateInstances` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}/recreateInstances` Flags the specified VM instances in the managed instance group to be immediately recreated. |
| `resize` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}/resize` Resizes the managed instance group. |
| `setInstanceTemplate` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}/setInstanceTemplate` Specifies the instance template to use when creating new instances in this group. |
| `setTargetPools` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}/setTargetPools` Modifies the target pools to which all instances in this managed instance group are assigned. |
| `updatePerInstanceConfigs` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroupManagers/{instanceGroupManager}/updatePerInstanceConfigs` Inserts or updates per-instance configurations for the managed instance group. |
| `resumeInstances` | The method `compute.v1.InstanceGroupManagersService.ResumeInstances` is not available in Google Cloud Dedicated in Germany. |
| `startInstances` | The method `compute.v1.InstanceGroupManagersService.StartInstances` is not available in Google Cloud Dedicated in Germany. |
| `stopInstances` | The method `compute.v1.InstanceGroupManagersService.StopInstances` is not available in Google Cloud Dedicated in Germany. |
| `suspendInstances` | The method `compute.v1.InstanceGroupManagersService.SuspendInstances` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.instanceGroups](/compute/docs/reference/rest/v1/instanceGroups)

| Methods | |
| --- | --- |
| `addInstances` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroups/{instanceGroup}/addInstances` Adds a list of instances to the specified instance group. |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/instanceGroups` Retrieves the list of instance groups and sorts them by zone. |
| `delete` | `DELETE /compute/v1/projects/{project}/zones/{zone}/instanceGroups/{instanceGroup}` Deletes the specified instance group. |
| `get` | `GET /compute/v1/projects/{project}/zones/{zone}/instanceGroups/{instanceGroup}` Returns the specified zonal instance group. |
| `insert` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroups` Creates an instance group in the specified project using the parameters that are included in the request. |
| `list` | `GET /compute/v1/projects/{project}/zones/{zone}/instanceGroups` Retrieves the list of zonal instance group resources contained within the specified zone. |
| `listInstances` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroups/{instanceGroup}/listInstances` Lists the instances in the specified instance group. |
| `removeInstances` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroups/{instanceGroup}/removeInstances` Removes one or more instances from the specified instance group, but does not delete those instances. |
| `setNamedPorts` | `POST /compute/v1/projects/{project}/zones/{zone}/instanceGroups/{instanceGroup}/setNamedPorts` Sets the named ports for the specified instance group. |
| `testIamPermissions` | The method `compute.v1.InstanceGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.instanceSettings](/compute/docs/reference/rest/v1/instanceSettings)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.InstanceSettingsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.InstanceSettingsService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.instanceTemplates](/compute/docs/reference/rest/v1/instanceTemplates)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/instanceTemplates/{instanceTemplate}` Deletes the specified instance template. |
| `get` | `GET /compute/v1/projects/{project}/global/instanceTemplates/{instanceTemplate}` Returns the specified instance template. |
| `insert` | `POST /compute/v1/projects/{project}/global/instanceTemplates` Creates an instance template in the specified project using the data that is included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/instanceTemplates` Retrieves a list of instance templates that are contained within the specified project. |
| `aggregatedList` | The method `compute.v1.InstanceTemplatesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.InstanceTemplatesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.InstanceTemplatesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.InstanceTemplatesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.instances](/compute/docs/reference/rest/v1/instances)

| Methods | |
| --- | --- |
| `addAccessConfig` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/addAccessConfig` Adds an access config to an instance's network interface. |
| `addResourcePolicies` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/addResourcePolicies` Adds existing resource policies to an instance. |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/instances` Retrieves an aggregated list of all of the instances in your project across all regions and zones. |
| `attachDisk` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/attachDisk` Attaches an existing Disk resource to an instance. |
| `bulkInsert` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/bulkInsert` Creates multiple instances. |
| `delete` | `DELETE /compute/v1/projects/{project}/zones/{zone}/instances/{instance}` Deletes the specified Instance resource. |
| `deleteAccessConfig` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/deleteAccessConfig` Deletes an access config from an instance's network interface. |
| `detachDisk` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/detachDisk` Detaches a disk from an instance. |
| `get` | `GET /compute/v1/projects/{project}/zones/{zone}/instances/{instance}` Returns the specified Instance resource. |
| `getEffectiveFirewalls` | `GET /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/getEffectiveFirewalls` Returns effective firewalls applied to an interface of the instance. |
| `getGuestAttributes` | `GET /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/getGuestAttributes` Returns the specified guest attributes entry. |
| `getScreenshot` | `GET /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/screenshot` Returns the screenshot from the specified instance. |
| `getSerialPortOutput` | `GET /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/serialPort` Returns the last 1 MB of serial port output from the specified instance. |
| `getShieldedInstanceIdentity` | `GET /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/getShieldedInstanceIdentity` Returns the Shielded Instance Identity of an instance |
| `insert` | `POST /compute/v1/projects/{project}/zones/{zone}/instances` Creates an instance resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/zones/{zone}/instances` Retrieves the list of instances contained within the specified zone. |
| `listReferrers` | `GET /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/referrers` Retrieves a list of resources that refer to the VM instance specified in the request. |
| `removeResourcePolicies` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/removeResourcePolicies` Removes resource policies from an instance. |
| `reset` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/reset` Performs a reset on the instance. |
| `setDeletionProtection` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{resource}/setDeletionProtection` Sets deletion protection on the instance. |
| `setDiskAutoDelete` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/setDiskAutoDelete` Sets the auto-delete flag for a disk attached to an instance. |
| `setLabels` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/setLabels` Sets labels on an instance. |
| `setMachineResources` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/setMachineResources` Changes the number and/or type of accelerator for a stopped instance to the values specified in the request. |
| `setMachineType` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/setMachineType` Changes the machine type for a stopped instance to the machine type specified in the request. |
| `setMetadata` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/setMetadata` Sets metadata for the specified instance to the data included in the request. |
| `setMinCpuPlatform` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/setMinCpuPlatform` Changes the minimum CPU platform that this instance should use. |
| `setScheduling` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/setScheduling` Sets an instance's scheduling options. |
| `setServiceAccount` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/setServiceAccount` Sets the service account on the instance. |
| `setShieldedInstanceIntegrityPolicy` | `PATCH /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/setShieldedInstanceIntegrityPolicy` Sets the Shielded Instance integrity policy for an instance. |
| `setTags` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/setTags` Sets [network tags](/vpc/docs/add-remove-network-tags) for the specified instance to the data included in the request. |
| `simulateMaintenanceEvent` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/simulateMaintenanceEvent` Simulates a host maintenance event on a VM. |
| `start` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/start` Starts an instance that was stopped using the [`instances().stop`](/compute/docs/reference/rest/v1/instances/stop) method. |
| `startWithEncryptionKey` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/startWithEncryptionKey` Starts an instance that was stopped using the [`instances().stop`](/compute/docs/reference/rest/v1/instances/stop) method. |
| `stop` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/stop` Stops a running instance, shutting it down cleanly, and allows you to restart the instance at a later time. |
| `update` | `PUT /compute/v1/projects/{project}/zones/{zone}/instances/{instance}` Updates an instance only if the necessary resources are available. |
| `updateAccessConfig` | `POST /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/updateAccessConfig` Updates the specified access config from an instance's network interface with the data included in the request. |
| `updateDisplayDevice` | `PATCH /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/updateDisplayDevice` Updates the Display config for a VM instance. |
| `updateNetworkInterface` | `PATCH /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/updateNetworkInterface` Updates an instance's network interface. |
| `updateShieldedInstanceConfig` | `PATCH /compute/v1/projects/{project}/zones/{zone}/instances/{instance}/updateShieldedInstanceConfig` Updates the Shielded Instance config for an instance. |
| `addNetworkInterface` | The method `compute.v1.InstancesService.AddNetworkInterface` is not available in Google Cloud Dedicated in Germany. |
| `deleteNetworkInterface` | The method `compute.v1.InstancesService.DeleteNetworkInterface` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.InstancesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `performMaintenance` | The method `compute.v1.InstancesService.PerformMaintenance` is not available in Google Cloud Dedicated in Germany. |
| `reportHostAsFaulty` | The method `compute.v1.InstancesService.ReportHostAsFaulty` is not available in Google Cloud Dedicated in Germany. |
| `resume` | The method `compute.v1.InstancesService.Resume` is not available in Google Cloud Dedicated in Germany. |
| `sendDiagnosticInterrupt` | The method `compute.v1.InstancesService.SendDiagnosticInterrupt` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.InstancesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setName` | The method `compute.v1.InstancesService.SetName` is not available in Google Cloud Dedicated in Germany. |
| `setSecurityPolicy` | The method `compute.v1.InstancesService.SetSecurityPolicy` is not available in Google Cloud Dedicated in Germany. |
| `suspend` | The method `compute.v1.InstancesService.Suspend` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.InstancesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.instantSnapshotGroups](/compute/docs/reference/rest/v1/instantSnapshotGroups)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.InstantSnapshotGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.InstantSnapshotGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.InstantSnapshotGroupsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.InstantSnapshotGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.InstantSnapshotGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.InstantSnapshotGroupsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.InstantSnapshotGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.instantSnapshots](/compute/docs/reference/rest/v1/instantSnapshots)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.v1.InstantSnapshotsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.InstantSnapshotsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.InstantSnapshotsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.InstantSnapshotsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.InstantSnapshotsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.InstantSnapshotsService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.InstantSnapshotsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.v1.InstantSnapshotsService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.InstantSnapshotsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.interconnectAttachmentGroups](/compute/docs/reference/rest/v1/interconnectAttachmentGroups)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.InterconnectAttachmentGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.InterconnectAttachmentGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.InterconnectAttachmentGroupsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `getOperationalStatus` | The method `compute.v1.InterconnectAttachmentGroupsService.GetOperationalStatus` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.InterconnectAttachmentGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.InterconnectAttachmentGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.InterconnectAttachmentGroupsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.InterconnectAttachmentGroupsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.InterconnectAttachmentGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.interconnectAttachments](/compute/docs/reference/rest/v1/interconnectAttachments)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/interconnectAttachments` Retrieves an aggregated list of interconnect attachments. |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/interconnectAttachments/{interconnectAttachment}` Deletes the specified interconnect attachment. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/interconnectAttachments/{interconnectAttachment}` Returns the specified interconnect attachment. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/interconnectAttachments` Creates an InterconnectAttachment in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/interconnectAttachments` Retrieves the list of interconnect attachments contained within the specified region. |
| `patch` | `PATCH /compute/v1/projects/{project}/regions/{region}/interconnectAttachments/{interconnectAttachment}` Updates the specified interconnect attachment with the data included in the request. |
| `setLabels` | The method `compute.v1.InterconnectAttachmentsService.SetLabels` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.interconnectGroups](/compute/docs/reference/rest/v1/interconnectGroups)

| Methods | |
| --- | --- |
| `createMembers` | The method `compute.v1.InterconnectGroupsService.CreateMembers` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.InterconnectGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.InterconnectGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.InterconnectGroupsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `getOperationalStatus` | The method `compute.v1.InterconnectGroupsService.GetOperationalStatus` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.InterconnectGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.InterconnectGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.InterconnectGroupsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.InterconnectGroupsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.InterconnectGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.interconnectLocations](/compute/docs/reference/rest/v1/interconnectLocations)

| Methods | |
| --- | --- |
| `get` | `GET /compute/v1/projects/{project}/global/interconnectLocations/{interconnectLocation}` Returns the details for the specified interconnect location. |
| `list` | `GET /compute/v1/projects/{project}/global/interconnectLocations` Retrieves the list of interconnect locations available to the specified project. |

## REST Resource: [v1.interconnectRemoteLocations](/compute/docs/reference/rest/v1/interconnectRemoteLocations)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.InterconnectRemoteLocationsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.InterconnectRemoteLocationsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.interconnects](/compute/docs/reference/rest/v1/interconnects)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/interconnects/{interconnect}` Deletes the specified Interconnect. |
| `get` | `GET /compute/v1/projects/{project}/global/interconnects/{interconnect}` Returns the specified Interconnect. |
| `getDiagnostics` | `GET /compute/v1/projects/{project}/global/interconnects/{interconnect}/getDiagnostics` Returns the `interconnectDiagnostics` for the specified Interconnect. |
| `insert` | `POST /compute/v1/projects/{project}/global/interconnects` Creates an Interconnect in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/interconnects` Retrieves the list of Interconnects available to the specified project. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/interconnects/{interconnect}` Updates the specified Interconnect with the data included in the request. |
| `getMacsecConfig` | The method `compute.v1.InterconnectsService.GetMacsecConfig` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.v1.InterconnectsService.SetLabels` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.licenseCodes](/compute/docs/reference/rest/v1/licenseCodes)

| Methods | |
| --- | --- |
| `get` | `GET /compute/v1/projects/{project}/global/licenseCodes/{licenseCode}` Return a specified license code. |
| `getIamPolicy` | The method `compute.v1.LicenseCodesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.LicenseCodesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.LicenseCodesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.licenses](/compute/docs/reference/rest/v1/licenses)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/licenses/{license}` Deletes the specified license. |
| `get` | `GET /compute/v1/projects/{project}/global/licenses/{license}` Returns the specified License resource. |
| `insert` | `POST /compute/v1/projects/{project}/global/licenses` Create a License resource in the specified project. |
| `list` | `GET /compute/v1/projects/{project}/global/licenses` Retrieves the list of licenses available in the specified project. |
| `getIamPolicy` | The method `compute.v1.LicensesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.LicensesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.LicensesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.v1.LicensesService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.machineImages](/compute/docs/reference/rest/v1/machineImages)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.MachineImagesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.MachineImagesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.MachineImagesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.MachineImagesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.MachineImagesService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.MachineImagesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.v1.MachineImagesService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.MachineImagesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.machineTypes](/compute/docs/reference/rest/v1/machineTypes)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/machineTypes` Retrieves an aggregated list of machine types. |
| `get` | `GET /compute/v1/projects/{project}/zones/{zone}/machineTypes/{machineType}` Returns the specified machine type. |
| `list` | `GET /compute/v1/projects/{project}/zones/{zone}/machineTypes` Retrieves a list of machine types available to the specified project. |

## REST Resource: [v1.managedRulesets](/compute/docs/reference/rest/v1/managedRulesets)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.ManagedRulesetsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.ManagedRulesetsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.networkAttachments](/compute/docs/reference/rest/v1/networkAttachments)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.v1.NetworkAttachmentsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.NetworkAttachmentsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.NetworkAttachmentsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.NetworkAttachmentsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.NetworkAttachmentsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.NetworkAttachmentsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.NetworkAttachmentsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.NetworkAttachmentsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.NetworkAttachmentsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.networkEdgeSecurityServices](/compute/docs/reference/rest/v1/networkEdgeSecurityServices)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.v1.NetworkEdgeSecurityServicesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.NetworkEdgeSecurityServicesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.NetworkEdgeSecurityServicesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.NetworkEdgeSecurityServicesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.NetworkEdgeSecurityServicesService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.networkEndpointGroups](/compute/docs/reference/rest/v1/networkEndpointGroups)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/networkEndpointGroups` Retrieves the list of network endpoint groups and sorts them by zone. |
| `attachNetworkEndpoints` | `POST /compute/v1/projects/{project}/zones/{zone}/networkEndpointGroups/{networkEndpointGroup}/attachNetworkEndpoints` Attach a list of network endpoints to the specified network endpoint group. |
| `delete` | `DELETE /compute/v1/projects/{project}/zones/{zone}/networkEndpointGroups/{networkEndpointGroup}` Deletes the specified network endpoint group. |
| `detachNetworkEndpoints` | `POST /compute/v1/projects/{project}/zones/{zone}/networkEndpointGroups/{networkEndpointGroup}/detachNetworkEndpoints` Detach a list of network endpoints from the specified network endpoint group. |
| `get` | `GET /compute/v1/projects/{project}/zones/{zone}/networkEndpointGroups/{networkEndpointGroup}` Returns the specified network endpoint group. |
| `insert` | `POST /compute/v1/projects/{project}/zones/{zone}/networkEndpointGroups` Creates a network endpoint group in the specified project using the parameters that are included in the request. |
| `list` | `GET /compute/v1/projects/{project}/zones/{zone}/networkEndpointGroups` Retrieves the list of network endpoint groups that are located in the specified project and zone. |
| `listNetworkEndpoints` | `POST /compute/v1/projects/{project}/zones/{zone}/networkEndpointGroups/{networkEndpointGroup}/listNetworkEndpoints` Lists the network endpoints in the specified network endpoint group. |
| `testIamPermissions` | The method `compute.v1.NetworkEndpointGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.networkFirewallPolicies](/compute/docs/reference/rest/v1/networkFirewallPolicies)

| Methods | |
| --- | --- |
| `addAssociation` | The method `compute.v1.NetworkFirewallPoliciesService.AddAssociation` is not available in Google Cloud Dedicated in Germany. |
| `addPacketMirroringRule` | The method `compute.v1.NetworkFirewallPoliciesService.AddPacketMirroringRule` is not available in Google Cloud Dedicated in Germany. |
| `addRule` | The method `compute.v1.NetworkFirewallPoliciesService.AddRule` is not available in Google Cloud Dedicated in Germany. |
| `aggregatedList` | The method `compute.v1.NetworkFirewallPoliciesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `cloneRules` | The method `compute.v1.NetworkFirewallPoliciesService.CloneRules` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.NetworkFirewallPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.NetworkFirewallPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getAssociation` | The method `compute.v1.NetworkFirewallPoliciesService.GetAssociation` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.NetworkFirewallPoliciesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `getPacketMirroringRule` | The method `compute.v1.NetworkFirewallPoliciesService.GetPacketMirroringRule` is not available in Google Cloud Dedicated in Germany. |
| `getRule` | The method `compute.v1.NetworkFirewallPoliciesService.GetRule` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.NetworkFirewallPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.NetworkFirewallPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.NetworkFirewallPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `patchPacketMirroringRule` | The method `compute.v1.NetworkFirewallPoliciesService.PatchPacketMirroringRule` is not available in Google Cloud Dedicated in Germany. |
| `patchRule` | The method `compute.v1.NetworkFirewallPoliciesService.PatchRule` is not available in Google Cloud Dedicated in Germany. |
| `removeAssociation` | The method `compute.v1.NetworkFirewallPoliciesService.RemoveAssociation` is not available in Google Cloud Dedicated in Germany. |
| `removePacketMirroringRule` | The method `compute.v1.NetworkFirewallPoliciesService.RemovePacketMirroringRule` is not available in Google Cloud Dedicated in Germany. |
| `removeRule` | The method `compute.v1.NetworkFirewallPoliciesService.RemoveRule` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.NetworkFirewallPoliciesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.NetworkFirewallPoliciesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.networkProfiles](/compute/docs/reference/rest/v1/networkProfiles)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.NetworkProfilesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.NetworkProfilesService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.networks](/compute/docs/reference/rest/v1/networks)

| Methods | |
| --- | --- |
| `addPeering` | `POST /compute/v1/projects/{project}/global/networks/{network}/addPeering` Adds a peering to the specified network. |
| `delete` | `DELETE /compute/v1/projects/{project}/global/networks/{network}` Deletes the specified network. |
| `get` | `GET /compute/v1/projects/{project}/global/networks/{network}` Returns the specified network. |
| `getEffectiveFirewalls` | `GET /compute/v1/projects/{project}/global/networks/{network}/getEffectiveFirewalls` Returns the effective firewalls on a given network. |
| `insert` | `POST /compute/v1/projects/{project}/global/networks` Creates a network in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/networks` Retrieves the list of networks available to the specified project. |
| `listPeeringRoutes` | `GET /compute/v1/projects/{project}/global/networks/{network}/listPeeringRoutes` Lists the peering routes exchanged over peering connection. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/networks/{network}` Patches the specified network with the data included in the request. |
| `removePeering` | `POST /compute/v1/projects/{project}/global/networks/{network}/removePeering` Removes a peering from the specified network. |
| `switchToCustomMode` | `POST /compute/v1/projects/{project}/global/networks/{network}/switchToCustomMode` Switches the network mode from auto subnet mode to custom subnet mode. |
| `updatePeering` | `PATCH /compute/v1/projects/{project}/global/networks/{network}/updatePeering` Updates the specified network peering with the data included in the request. |
| `cancelRequestRemovePeering` | The method `compute.v1.NetworksService.CancelRequestRemovePeering` is not available in Google Cloud Dedicated in Germany. |
| `requestRemovePeering` | The method `compute.v1.NetworksService.RequestRemovePeering` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.nodeGroups](/compute/docs/reference/rest/v1/nodeGroups)

| Methods | |
| --- | --- |
| `addNodes` | `POST /compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}/addNodes` Adds specified number of nodes to the node group. |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/nodeGroups` Retrieves an aggregated list of node groups. |
| `delete` | `DELETE /compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}` Deletes the specified NodeGroup resource. |
| `deleteNodes` | `POST /compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}/deleteNodes` Deletes specified nodes from the node group. |
| `get` | `GET /compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}` Returns the specified NodeGroup. |
| `insert` | `POST /compute/v1/projects/{project}/zones/{zone}/nodeGroups` Creates a NodeGroup resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/zones/{zone}/nodeGroups` Retrieves a list of node groups available to the specified project. |
| `listNodes` | `POST /compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}/listNodes` Lists nodes in the node group. |
| `patch` | `PATCH /compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}` Updates the specified node group. |
| `setNodeTemplate` | `POST /compute/v1/projects/{project}/zones/{zone}/nodeGroups/{nodeGroup}/setNodeTemplate` Updates the node template of the node group. |
| `getIamPolicy` | The method `compute.v1.NodeGroupsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `performMaintenance` | The method `compute.v1.NodeGroupsService.PerformMaintenance` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.NodeGroupsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `simulateMaintenanceEvent` | The method `compute.v1.NodeGroupsService.SimulateMaintenanceEvent` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.NodeGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.nodeTemplates](/compute/docs/reference/rest/v1/nodeTemplates)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/nodeTemplates` Retrieves an aggregated list of node templates. |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/nodeTemplates/{nodeTemplate}` Deletes the specified NodeTemplate resource. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/nodeTemplates/{nodeTemplate}` Returns the specified node template. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/nodeTemplates` Creates a NodeTemplate resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/nodeTemplates` Retrieves a list of node templates available to the specified project. |
| `getIamPolicy` | The method `compute.v1.NodeTemplatesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.NodeTemplatesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.NodeTemplatesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.nodeTypes](/compute/docs/reference/rest/v1/nodeTypes)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/nodeTypes` Retrieves an aggregated list of node types. |
| `get` | `GET /compute/v1/projects/{project}/zones/{zone}/nodeTypes/{nodeType}` Returns the specified node type. |
| `list` | `GET /compute/v1/projects/{project}/zones/{zone}/nodeTypes` Retrieves a list of node types available to the specified project. |

## REST Resource: [v1.organizationSecurityPolicies](/compute/docs/reference/rest/v1/organizationSecurityPolicies)

| Methods | |
| --- | --- |
| `addAssociation` | The method `compute.v1.OrganizationSecurityPoliciesService.AddAssociation` is not available in Google Cloud Dedicated in Germany. |
| `addRule` | The method `compute.v1.OrganizationSecurityPoliciesService.AddRule` is not available in Google Cloud Dedicated in Germany. |
| `copyRules` | The method `compute.v1.OrganizationSecurityPoliciesService.CopyRules` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.OrganizationSecurityPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.OrganizationSecurityPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getAssociation` | The method `compute.v1.OrganizationSecurityPoliciesService.GetAssociation` is not available in Google Cloud Dedicated in Germany. |
| `getRule` | The method `compute.v1.OrganizationSecurityPoliciesService.GetRule` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.OrganizationSecurityPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.OrganizationSecurityPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `listAssociations` | The method `compute.v1.OrganizationSecurityPoliciesService.ListAssociations` is not available in Google Cloud Dedicated in Germany. |
| `listPreconfiguredExpressionSets` | The method `compute.v1.OrganizationSecurityPoliciesService.ListPreconfiguredExpressionSets` is not available in Google Cloud Dedicated in Germany. |
| `move` | The method `compute.v1.OrganizationSecurityPoliciesService.Move` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.OrganizationSecurityPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `patchRule` | The method `compute.v1.OrganizationSecurityPoliciesService.PatchRule` is not available in Google Cloud Dedicated in Germany. |
| `removeAssociation` | The method `compute.v1.OrganizationSecurityPoliciesService.RemoveAssociation` is not available in Google Cloud Dedicated in Germany. |
| `removeRule` | The method `compute.v1.OrganizationSecurityPoliciesService.RemoveRule` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.packetMirrorings](/compute/docs/reference/rest/v1/packetMirrorings)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/packetMirrorings` Retrieves an aggregated list of packetMirrorings. |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/packetMirrorings/{packetMirroring}` Deletes the specified PacketMirroring resource. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/packetMirrorings/{packetMirroring}` Returns the specified PacketMirroring resource. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/packetMirrorings` Creates a PacketMirroring resource in the specified project and region using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/packetMirrorings` Retrieves a list of PacketMirroring resources available to the specified project and region. |
| `patch` | `PATCH /compute/v1/projects/{project}/regions/{region}/packetMirrorings/{packetMirroring}` Patches the specified PacketMirroring resource with the data included in the request. |
| `testIamPermissions` | The method `compute.v1.PacketMirroringsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.previewFeatures](/compute/docs/reference/rest/v1/previewFeatures)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.PreviewFeaturesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.PreviewFeaturesService.List` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.v1.PreviewFeaturesService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projectViews](/compute/docs/reference/rest/v1/projectViews)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.ProjectViewsService.Get` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects](/compute/docs/reference/rest/v1/projects)

| Methods | |
| --- | --- |
| `disableXpnHost` | `POST /compute/v1/projects/{project}/disableXpnHost` Disable this project as a shared VPC host project. |
| `disableXpnResource` | `POST /compute/v1/projects/{project}/disableXpnResource` Disable a service resource (also known as service project) associated with this host project. |
| `enableXpnHost` | `POST /compute/v1/projects/{project}/enableXpnHost` Enable this project as a shared VPC host project. |
| `enableXpnResource` | `POST /compute/v1/projects/{project}/enableXpnResource` Enable service resource (a.k.a service project) for a host project, so that subnets in the host project can be used by instances in the service project. |
| `get` | `GET /compute/v1/projects/{project}` Returns the specified Project resource. |
| `getXpnHost` | `GET /compute/v1/projects/{project}/getXpnHost` Gets the shared VPC host project that this project links to. |
| `getXpnResources` | `GET /compute/v1/projects/{project}/getXpnResources` Gets service resources (a.k.a service project) associated with this host project. |
| `listXpnHosts` | `POST /compute/v1/projects/{project}/listXpnHosts` Lists all shared VPC host projects visible to the user in an organization. |
| `moveDisk **(deprecated)**` | `POST /compute/v1/projects/{project}/moveDisk` Moves a persistent disk from one zone to another. |
| `moveInstance **(deprecated)**` | `POST /compute/v1/projects/{project}/moveInstance` Moves an instance and its attached persistent disks from one zone to another. |
| `setCommonInstanceMetadata` | `POST /compute/v1/projects/{project}/setCommonInstanceMetadata` Sets metadata common to all instances within the specified project using the data included in the request. |
| `setDefaultNetworkTier` | `POST /compute/v1/projects/{project}/setDefaultNetworkTier` Sets the default network tier of the project. |
| `setUsageExportBucket` | `POST /compute/v1/projects/{project}/setUsageExportBucket` Enables the usage export feature and sets the [usage export bucket](/compute/docs/usage-export) where reports are stored. |
| `setCloudArmorTier` | The method `compute.v1.ProjectsService.SetCloudArmorTier` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.publicAdvertisedPrefixes](/compute/docs/reference/rest/v1/publicAdvertisedPrefixes)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/publicAdvertisedPrefixes/{publicAdvertisedPrefix}` Deletes the specified PublicAdvertisedPrefix |
| `get` | `GET /compute/v1/projects/{project}/global/publicAdvertisedPrefixes/{publicAdvertisedPrefix}` Returns the specified PublicAdvertisedPrefix resource. |
| `insert` | `POST /compute/v1/projects/{project}/global/publicAdvertisedPrefixes` Creates a PublicAdvertisedPrefix in the specified project using the parameters that are included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/publicAdvertisedPrefixes` Lists the PublicAdvertisedPrefixes for a project. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/publicAdvertisedPrefixes/{publicAdvertisedPrefix}` Patches the specified Router resource with the data included in the request. |
| `announce` | The method `compute.v1.PublicAdvertisedPrefixesService.Announce` is not available in Google Cloud Dedicated in Germany. |
| `withdraw` | The method `compute.v1.PublicAdvertisedPrefixesService.Withdraw` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.publicDelegatedPrefixes](/compute/docs/reference/rest/v1/publicDelegatedPrefixes)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/publicDelegatedPrefixes` Lists all PublicDelegatedPrefix resources owned by the specific project across all scopes. |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/publicDelegatedPrefixes/{publicDelegatedPrefix}` Deletes the specified PublicDelegatedPrefix in the given region. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/publicDelegatedPrefixes/{publicDelegatedPrefix}` Returns the specified PublicDelegatedPrefix resource in the given region. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/publicDelegatedPrefixes` Creates a PublicDelegatedPrefix in the specified project in the given region using the parameters that are included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/publicDelegatedPrefixes` Lists the PublicDelegatedPrefixes for a project in the given region. |
| `patch` | `PATCH /compute/v1/projects/{project}/regions/{region}/publicDelegatedPrefixes/{publicDelegatedPrefix}` Patches the specified PublicDelegatedPrefix resource with the data included in the request. |
| `announce` | The method `compute.v1.PublicDelegatedPrefixesService.Announce` is not available in Google Cloud Dedicated in Germany. |
| `withdraw` | The method `compute.v1.PublicDelegatedPrefixesService.Withdraw` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionAutoscalers](/compute/docs/reference/rest/v1/regionAutoscalers)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/autoscalers/{autoscaler}` Deletes the specified autoscaler. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/autoscalers/{autoscaler}` Returns the specified autoscaler. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/autoscalers` Creates an autoscaler in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/autoscalers` Retrieves a list of autoscalers contained within the specified region. |
| `patch` | `PATCH /compute/v1/projects/{project}/regions/{region}/autoscalers` Updates an autoscaler in the specified project using the data included in the request. |
| `update` | `PUT /compute/v1/projects/{project}/regions/{region}/autoscalers` Updates an autoscaler in the specified project using the data included in the request. |
| `testIamPermissions` | The method `compute.v1.RegionAutoscalersService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionBackendBuckets](/compute/docs/reference/rest/v1/regionBackendBuckets)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.RegionBackendBucketsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionBackendBucketsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.RegionBackendBucketsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionBackendBucketsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionBackendBucketsService.List` is not available in Google Cloud Dedicated in Germany. |
| `listUsable` | The method `compute.v1.RegionBackendBucketsService.ListUsable` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.RegionBackendBucketsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.RegionBackendBucketsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.RegionBackendBucketsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionBackendServices](/compute/docs/reference/rest/v1/regionBackendServices)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/backendServices/{backendService}` Deletes the specified regional BackendService resource. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/backendServices/{backendService}` Returns the specified regional BackendService resource. |
| `getHealth` | `POST /compute/v1/projects/{project}/regions/{region}/backendServices/{backendService}/getHealth` Gets the most recent health check results for this regional BackendService. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/backendServices` Creates a regional BackendService resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/backendServices` Retrieves the list of regional BackendService resources available to the specified project in the given region. |
| `patch` | `PATCH /compute/v1/projects/{project}/regions/{region}/backendServices/{backendService}` Updates the specified regional BackendService resource with the data included in the request. |
| `update` | `PUT /compute/v1/projects/{project}/regions/{region}/backendServices/{backendService}` Updates the specified regional BackendService resource with the data included in the request. |
| `getIamPolicy` | The method `compute.v1.RegionBackendServicesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `listUsable` | The method `compute.v1.RegionBackendServicesService.ListUsable` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.RegionBackendServicesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setSecurityPolicy` | The method `compute.v1.RegionBackendServicesService.SetSecurityPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.RegionBackendServicesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionCommitments](/compute/docs/reference/rest/v1/regionCommitments)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/commitments` Retrieves an aggregated list of commitments by region. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/commitments/{commitment}` Returns the specified commitment resource. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/commitments` Creates a commitment in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/commitments` Retrieves a list of commitments contained within the specified region. |
| `update` | The method `compute.v1.RegionCommitmentsService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionCompositeHealthChecks](/compute/docs/reference/rest/v1/regionCompositeHealthChecks)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.v1.RegionCompositeHealthChecksService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.RegionCompositeHealthChecksService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionCompositeHealthChecksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getHealth` | The method `compute.v1.RegionCompositeHealthChecksService.GetHealth` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionCompositeHealthChecksService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionCompositeHealthChecksService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.RegionCompositeHealthChecksService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.RegionCompositeHealthChecksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionDiskTypes](/compute/docs/reference/rest/v1/regionDiskTypes)

| Methods | |
| --- | --- |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/diskTypes/{diskType}` Returns the specified regional disk type. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/diskTypes` Retrieves a list of regional disk types available to the specified project. |

## REST Resource: [v1.regionDisks](/compute/docs/reference/rest/v1/regionDisks)

| Methods | |
| --- | --- |
| `addResourcePolicies` | `POST /compute/v1/projects/{project}/regions/{region}/disks/{disk}/addResourcePolicies` Adds existing resource policies to a regional disk. |
| `createSnapshot` | `POST /compute/v1/projects/{project}/regions/{region}/disks/{disk}/createSnapshot` Creates a snapshot of a specified persistent disk. |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/disks/{disk}` Deletes the specified regional persistent disk. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/disks/{disk}` Returns a specified regional persistent disk. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/disks` Creates a persistent regional disk in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/disks` Retrieves the list of persistent disks contained within the specified region. |
| `removeResourcePolicies` | `POST /compute/v1/projects/{project}/regions/{region}/disks/{disk}/removeResourcePolicies` Removes resource policies from a regional disk. |
| `resize` | `POST /compute/v1/projects/{project}/regions/{region}/disks/{disk}/resize` Resizes the specified regional persistent disk. |
| `setLabels` | `POST /compute/v1/projects/{project}/regions/{region}/disks/{resource}/setLabels` Sets the labels on the target regional disk. |
| `bulkInsert` | The method `compute.v1.RegionDisksService.BulkInsert` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.RegionDisksService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.RegionDisksService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `startAsyncReplication` | The method `compute.v1.RegionDisksService.StartAsyncReplication` is not available in Google Cloud Dedicated in Germany. |
| `stopAsyncReplication` | The method `compute.v1.RegionDisksService.StopAsyncReplication` is not available in Google Cloud Dedicated in Germany. |
| `stopGroupAsyncReplication` | The method `compute.v1.RegionDisksService.StopGroupAsyncReplication` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.RegionDisksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.v1.RegionDisksService.Update` is not available in Google Cloud Dedicated in Germany. |
| `updateKmsKey` | The method `compute.v1.RegionDisksService.UpdateKmsKey` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionHealthAggregationPolicies](/compute/docs/reference/rest/v1/regionHealthAggregationPolicies)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.v1.RegionHealthAggregationPoliciesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.RegionHealthAggregationPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionHealthAggregationPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionHealthAggregationPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionHealthAggregationPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.RegionHealthAggregationPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.RegionHealthAggregationPoliciesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionHealthCheckServices](/compute/docs/reference/rest/v1/regionHealthCheckServices)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/healthCheckServices/{healthCheckService}` Deletes the specified regional HealthCheckService. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/healthCheckServices/{healthCheckService}` Returns the specified regional `HealthCheckService` resource. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/healthCheckServices` Creates a regional `HealthCheckService` resource in the specified project and region using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/healthCheckServices` Lists all the `HealthCheckService` resources that have been configured for the specified project in the given region. |
| `patch` | `PATCH /compute/v1/projects/{project}/regions/{region}/healthCheckServices/{healthCheckService}` Updates the specified regional `HealthCheckService` resource with the data included in the request. |
| `aggregatedList` | The method `compute.v1.RegionHealthCheckServicesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.RegionHealthCheckServicesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionHealthChecks](/compute/docs/reference/rest/v1/regionHealthChecks)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/healthChecks/{healthCheck}` Deletes the specified HealthCheck resource. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/healthChecks/{healthCheck}` Returns the specified HealthCheck resource. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/healthChecks` Creates a HealthCheck resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/healthChecks` Retrieves the list of HealthCheck resources available to the specified project. |
| `patch` | `PATCH /compute/v1/projects/{project}/regions/{region}/healthChecks/{healthCheck}` Updates a HealthCheck resource in the specified project using the data included in the request. |
| `update` | `PUT /compute/v1/projects/{project}/regions/{region}/healthChecks/{healthCheck}` Updates a HealthCheck resource in the specified project using the data included in the request. |
| `testIamPermissions` | The method `compute.v1.RegionHealthChecksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionHealthSources](/compute/docs/reference/rest/v1/regionHealthSources)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.v1.RegionHealthSourcesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.RegionHealthSourcesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionHealthSourcesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getHealth` | The method `compute.v1.RegionHealthSourcesService.GetHealth` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionHealthSourcesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionHealthSourcesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.RegionHealthSourcesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.RegionHealthSourcesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionInstanceGroupManagerResizeRequests](/compute/docs/reference/rest/v1/regionInstanceGroupManagerResizeRequests)

| Methods | |
| --- | --- |
| `cancel` | The method `compute.v1.RegionInstanceGroupManagerResizeRequestsService.Cancel` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.RegionInstanceGroupManagerResizeRequestsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionInstanceGroupManagerResizeRequestsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionInstanceGroupManagerResizeRequestsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionInstanceGroupManagerResizeRequestsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionInstanceGroupManagers](/compute/docs/reference/rest/v1/regionInstanceGroupManagers)

| Methods | |
| --- | --- |
| `abandonInstances` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}/abandonInstances` Flags the specified instances to be immediately removed from the managed instance group. |
| `applyUpdatesToInstances` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}/applyUpdatesToInstances` Apply updates to selected instances the managed instance group. |
| `createInstances` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}/createInstances` Creates instances with per-instance configurations in this regional managed instance group. |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}` Deletes the specified managed instance group and all of the instances in that group. |
| `deleteInstances` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}/deleteInstances` Flags the specified instances in the managed instance group to be immediately deleted. |
| `deletePerInstanceConfigs` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}/deletePerInstanceConfigs` Deletes selected per-instance configurations for the managed instance group. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}` Returns all of the details about the specified managed instance group. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers` Creates a managed instance group using the information that you specify in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers` Retrieves the list of managed instance groups that are contained within the specified region. |
| `listErrors` | `GET /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}/listErrors` Lists all errors thrown by actions on instances for a given regional managed instance group. |
| `listManagedInstances` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}/listManagedInstances` Lists the instances in the managed instance group and instances that are scheduled to be created. |
| `listPerInstanceConfigs` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}/listPerInstanceConfigs` Lists all of the per-instance configurations defined for the managed instance group. |
| `patch` | `PATCH /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}` Updates a managed instance group using the information that you specify in the request. |
| `patchPerInstanceConfigs` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}/patchPerInstanceConfigs` Inserts or patches per-instance configurations for the managed instance group. |
| `recreateInstances` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}/recreateInstances` Flags the specified VM instances in the managed instance group to be immediately recreated. |
| `resize` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}/resize` Changes the intended size of the managed instance group. |
| `setInstanceTemplate` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}/setInstanceTemplate` Sets the instance template to use when creating new instances or recreating instances in this group. |
| `setTargetPools` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}/setTargetPools` Modifies the target pools to which all new instances in this group are assigned. |
| `updatePerInstanceConfigs` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroupManagers/{instanceGroupManager}/updatePerInstanceConfigs` Inserts or updates per-instance configurations for the managed instance group. |
| `resumeInstances` | The method `compute.v1.RegionInstanceGroupManagersService.ResumeInstances` is not available in Google Cloud Dedicated in Germany. |
| `startInstances` | The method `compute.v1.RegionInstanceGroupManagersService.StartInstances` is not available in Google Cloud Dedicated in Germany. |
| `stopInstances` | The method `compute.v1.RegionInstanceGroupManagersService.StopInstances` is not available in Google Cloud Dedicated in Germany. |
| `suspendInstances` | The method `compute.v1.RegionInstanceGroupManagersService.SuspendInstances` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionInstanceGroups](/compute/docs/reference/rest/v1/regionInstanceGroups)

| Methods | |
| --- | --- |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/instanceGroups/{instanceGroup}` Returns the specified instance group resource. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/instanceGroups` Retrieves the list of instance group resources contained within the specified region. |
| `listInstances` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroups/{instanceGroup}/listInstances` Lists the instances in the specified instance group and displays information about the named ports. |
| `setNamedPorts` | `POST /compute/v1/projects/{project}/regions/{region}/instanceGroups/{instanceGroup}/setNamedPorts` Sets the named ports for the specified regional instance group. |
| `testIamPermissions` | The method `compute.v1.RegionInstanceGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionInstanceTemplates](/compute/docs/reference/rest/v1/regionInstanceTemplates)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.RegionInstanceTemplatesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionInstanceTemplatesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionInstanceTemplatesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionInstanceTemplatesService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionInstances](/compute/docs/reference/rest/v1/regionInstances)

| Methods | |
| --- | --- |
| `bulkInsert` | `POST /compute/v1/projects/{project}/regions/{region}/instances/bulkInsert` Creates multiple instances in a given region. |

## REST Resource: [v1.regionInstantSnapshotGroups](/compute/docs/reference/rest/v1/regionInstantSnapshotGroups)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.RegionInstantSnapshotGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionInstantSnapshotGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.RegionInstantSnapshotGroupsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionInstantSnapshotGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionInstantSnapshotGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.RegionInstantSnapshotGroupsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.RegionInstantSnapshotGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionInstantSnapshots](/compute/docs/reference/rest/v1/regionInstantSnapshots)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.RegionInstantSnapshotsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionInstantSnapshotsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.RegionInstantSnapshotsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionInstantSnapshotsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionInstantSnapshotsService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.RegionInstantSnapshotsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.v1.RegionInstantSnapshotsService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.RegionInstantSnapshotsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionNetworkEndpointGroups](/compute/docs/reference/rest/v1/regionNetworkEndpointGroups)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/networkEndpointGroups/{networkEndpointGroup}` Deletes the specified network endpoint group. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/networkEndpointGroups/{networkEndpointGroup}` Returns the specified network endpoint group. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/networkEndpointGroups` Creates a network endpoint group in the specified project using the parameters that are included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/networkEndpointGroups` Retrieves the list of regional network endpoint groups available to the specified project in the given region. |
| `attachNetworkEndpoints` | The method `compute.v1.RegionNetworkEndpointGroupsService.AttachNetworkEndpoints` is not available in Google Cloud Dedicated in Germany. |
| `detachNetworkEndpoints` | The method `compute.v1.RegionNetworkEndpointGroupsService.DetachNetworkEndpoints` is not available in Google Cloud Dedicated in Germany. |
| `listNetworkEndpoints` | The method `compute.v1.RegionNetworkEndpointGroupsService.ListNetworkEndpoints` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionNetworkFirewallPolicies](/compute/docs/reference/rest/v1/regionNetworkFirewallPolicies)

| Methods | |
| --- | --- |
| `addAssociation` | The method `compute.v1.RegionNetworkFirewallPoliciesService.AddAssociation` is not available in Google Cloud Dedicated in Germany. |
| `addRule` | The method `compute.v1.RegionNetworkFirewallPoliciesService.AddRule` is not available in Google Cloud Dedicated in Germany. |
| `cloneRules` | The method `compute.v1.RegionNetworkFirewallPoliciesService.CloneRules` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.RegionNetworkFirewallPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionNetworkFirewallPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getAssociation` | The method `compute.v1.RegionNetworkFirewallPoliciesService.GetAssociation` is not available in Google Cloud Dedicated in Germany. |
| `getEffectiveFirewalls` | The method `compute.v1.RegionNetworkFirewallPoliciesService.GetEffectiveFirewalls` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.RegionNetworkFirewallPoliciesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `getRule` | The method `compute.v1.RegionNetworkFirewallPoliciesService.GetRule` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionNetworkFirewallPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionNetworkFirewallPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.RegionNetworkFirewallPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `patchAssociation` | The method `compute.v1.RegionNetworkFirewallPoliciesService.PatchAssociation` is not available in Google Cloud Dedicated in Germany. |
| `patchRule` | The method `compute.v1.RegionNetworkFirewallPoliciesService.PatchRule` is not available in Google Cloud Dedicated in Germany. |
| `removeAssociation` | The method `compute.v1.RegionNetworkFirewallPoliciesService.RemoveAssociation` is not available in Google Cloud Dedicated in Germany. |
| `removeRule` | The method `compute.v1.RegionNetworkFirewallPoliciesService.RemoveRule` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.RegionNetworkFirewallPoliciesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.RegionNetworkFirewallPoliciesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionNotificationEndpoints](/compute/docs/reference/rest/v1/regionNotificationEndpoints)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/notificationEndpoints/{notificationEndpoint}` Deletes the specified NotificationEndpoint in the given region |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/notificationEndpoints/{notificationEndpoint}` Returns the specified NotificationEndpoint resource in the given region. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/notificationEndpoints` Create a NotificationEndpoint in the specified project in the given region using the parameters that are included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/notificationEndpoints` Lists the NotificationEndpoints for a project in the given region. |
| `aggregatedList` | The method `compute.v1.RegionNotificationEndpointsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.RegionNotificationEndpointsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionOperations](/compute/docs/reference/rest/v1/regionOperations)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/operations/{operation}` Deletes the specified region-specific Operations resource. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/operations/{operation}` Retrieves the specified region-specific Operations resource. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/operations` Retrieves a list of Operation resources contained within the specified region. |
| `wait` | `POST /compute/v1/projects/{project}/regions/{region}/operations/{operation}/wait` Waits for the specified Operation resource to return as `DONE` or for the request to approach the 2 minute deadline, and retrieves the specified Operation resource. |

## REST Resource: [v1.regionSecurityPolicies](/compute/docs/reference/rest/v1/regionSecurityPolicies)

| Methods | |
| --- | --- |
| `addRule` | The method `compute.v1.RegionSecurityPoliciesService.AddRule` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.RegionSecurityPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionSecurityPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getRule` | The method `compute.v1.RegionSecurityPoliciesService.GetRule` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionSecurityPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionSecurityPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.RegionSecurityPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `patchRule` | The method `compute.v1.RegionSecurityPoliciesService.PatchRule` is not available in Google Cloud Dedicated in Germany. |
| `removeRule` | The method `compute.v1.RegionSecurityPoliciesService.RemoveRule` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.v1.RegionSecurityPoliciesService.SetLabels` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionSnapshotSettings](/compute/docs/reference/rest/v1/regionSnapshotSettings)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.RegionSnapshotSettingsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.RegionSnapshotSettingsService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionSnapshots](/compute/docs/reference/rest/v1/regionSnapshots)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.RegionSnapshotsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionSnapshotsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.RegionSnapshotsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionSnapshotsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionSnapshotsService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.RegionSnapshotsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.v1.RegionSnapshotsService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.RegionSnapshotsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `updateKmsKey` | The method `compute.v1.RegionSnapshotsService.UpdateKmsKey` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionSslCertificates](/compute/docs/reference/rest/v1/regionSslCertificates)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/sslCertificates/{sslCertificate}` Deletes the specified SslCertificate resource in the region. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/sslCertificates/{sslCertificate}` Returns the specified SslCertificate resource in the specified region. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/sslCertificates` Creates a SslCertificate resource in the specified project and region using the data included in the request |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/sslCertificates` Retrieves the list of SslCertificate resources available to the specified project in the specified region. |

## REST Resource: [v1.regionSslPolicies](/compute/docs/reference/rest/v1/regionSslPolicies)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.RegionSslPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionSslPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionSslPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionSslPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `listAvailableFeatures` | The method `compute.v1.RegionSslPoliciesService.ListAvailableFeatures` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.RegionSslPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionTargetHttpProxies](/compute/docs/reference/rest/v1/regionTargetHttpProxies)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/targetHttpProxies/{targetHttpProxy}` Deletes the specified TargetHttpProxy resource. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/targetHttpProxies/{targetHttpProxy}` Returns the specified TargetHttpProxy resource in the specified region. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/targetHttpProxies` Creates a TargetHttpProxy resource in the specified project and region using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/targetHttpProxies` Retrieves the list of TargetHttpProxy resources available to the specified project in the specified region. |
| `setUrlMap` | `POST /compute/v1/projects/{project}/regions/{region}/targetHttpProxies/{targetHttpProxy}/setUrlMap` Changes the URL map for TargetHttpProxy. |

## REST Resource: [v1.regionTargetHttpsProxies](/compute/docs/reference/rest/v1/regionTargetHttpsProxies)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/targetHttpsProxies/{targetHttpsProxy}` Deletes the specified TargetHttpsProxy resource. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/targetHttpsProxies/{targetHttpsProxy}` Returns the specified TargetHttpsProxy resource in the specified region. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/targetHttpsProxies` Creates a TargetHttpsProxy resource in the specified project and region using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/targetHttpsProxies` Retrieves the list of TargetHttpsProxy resources available to the specified project in the specified region. |
| `setSslCertificates` | `POST /compute/v1/projects/{project}/regions/{region}/targetHttpsProxies/{targetHttpsProxy}/setSslCertificates` Replaces SslCertificates for TargetHttpsProxy. |
| `setUrlMap` | `POST /compute/v1/projects/{project}/regions/{region}/targetHttpsProxies/{targetHttpsProxy}/setUrlMap` Changes the URL map for TargetHttpsProxy. |
| `patch` | The method `compute.v1.RegionTargetHttpsProxiesService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionTargetTcpProxies](/compute/docs/reference/rest/v1/regionTargetTcpProxies)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.RegionTargetTcpProxiesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionTargetTcpProxiesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionTargetTcpProxiesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionTargetTcpProxiesService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regionUrlMaps](/compute/docs/reference/rest/v1/regionUrlMaps)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/urlMaps/{urlMap}` Deletes the specified UrlMap resource. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/urlMaps/{urlMap}` Returns the specified UrlMap resource. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/urlMaps` Creates a UrlMap resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/urlMaps` Retrieves the list of UrlMap resources available to the specified project in the specified region. |
| `patch` | `PATCH /compute/v1/projects/{project}/regions/{region}/urlMaps/{urlMap}` Patches the specified UrlMap resource with the data included in the request. |
| `update` | `PUT /compute/v1/projects/{project}/regions/{region}/urlMaps/{urlMap}` Updates the specified UrlMap resource with the data included in the request. |
| `validate` | `POST /compute/v1/projects/{project}/regions/{region}/urlMaps/{urlMap}/validate` Runs static validation for the UrlMap. |

## REST Resource: [v1.regionZones](/compute/docs/reference/rest/v1/regionZones)

| Methods | |
| --- | --- |
| `list` | The method `compute.v1.RegionZonesService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.regions](/compute/docs/reference/rest/v1/regions)

| Methods | |
| --- | --- |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}` Returns the specified Region resource. |
| `list` | `GET /compute/v1/projects/{project}/regions` Retrieves the list of region resources available to the specified project. |

## REST Resource: [v1.reliabilityRisks](/compute/docs/reference/rest/v1/reliabilityRisks)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.ReliabilityRisksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.ReliabilityRisksService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.reservationBlocks](/compute/docs/reference/rest/v1/reservationBlocks)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.ReservationBlocksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.ReservationBlocksService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.ReservationBlocksService.List` is not available in Google Cloud Dedicated in Germany. |
| `performMaintenance` | The method `compute.v1.ReservationBlocksService.PerformMaintenance` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.ReservationBlocksService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.ReservationBlocksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.reservationSlots](/compute/docs/reference/rest/v1/reservationSlots)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.ReservationSlotsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getHealth` | The method `compute.v1.ReservationSlotsService.GetHealth` is not available in Google Cloud Dedicated in Germany. |
| `getVersion` | The method `compute.v1.ReservationSlotsService.GetVersion` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.ReservationSlotsService.List` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.v1.ReservationSlotsService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.reservationSubBlocks](/compute/docs/reference/rest/v1/reservationSubBlocks)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.ReservationSubBlocksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.ReservationSubBlocksService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `getVersion` | The method `compute.v1.ReservationSubBlocksService.GetVersion` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.ReservationSubBlocksService.List` is not available in Google Cloud Dedicated in Germany. |
| `performMaintenance` | The method `compute.v1.ReservationSubBlocksService.PerformMaintenance` is not available in Google Cloud Dedicated in Germany. |
| `reportFaulty` | The method `compute.v1.ReservationSubBlocksService.ReportFaulty` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.ReservationSubBlocksService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.ReservationSubBlocksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.reservations](/compute/docs/reference/rest/v1/reservations)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.v1.AllocationsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.AllocationsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.AllocationsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.AllocationsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.AllocationsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.AllocationsService.List` is not available in Google Cloud Dedicated in Germany. |
| `performMaintenance` | The method `compute.v1.AllocationsService.PerformMaintenance` is not available in Google Cloud Dedicated in Germany. |
| `resize` | The method `compute.v1.AllocationsService.Resize` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.AllocationsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.AllocationsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.v1.AllocationsService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.resourcePolicies](/compute/docs/reference/rest/v1/resourcePolicies)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/resourcePolicies` Retrieves an aggregated list of resource policies. |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/resourcePolicies/{resourcePolicy}` Deletes the specified resource policy. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/resourcePolicies/{resourcePolicy}` Retrieves all information of the specified resource policy. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/resourcePolicies` Creates a new resource policy. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/resourcePolicies` A list all the resource policies that have been configured for the specified project in specified region. |
| `getIamPolicy` | The method `compute.v1.ResourcePoliciesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.ResourcePoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.ResourcePoliciesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.ResourcePoliciesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.rolloutPlans](/compute/docs/reference/rest/v1/rolloutPlans)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.RolloutPlansService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RolloutPlansService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RolloutPlansService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RolloutPlansService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.rollouts](/compute/docs/reference/rest/v1/rollouts)

| Methods | |
| --- | --- |
| `advance` | The method `compute.v1.RolloutsService.Advance` is not available in Google Cloud Dedicated in Germany. |
| `cancel` | The method `compute.v1.RolloutsService.Cancel` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.RolloutsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RolloutsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RolloutsService.List` is not available in Google Cloud Dedicated in Germany. |
| `pause` | The method `compute.v1.RolloutsService.Pause` is not available in Google Cloud Dedicated in Germany. |
| `resume` | The method `compute.v1.RolloutsService.Resume` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.routers](/compute/docs/reference/rest/v1/routers)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.v1.RegionRoutersService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.RegionRoutersService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `deleteNamedSet` | The method `compute.v1.RegionRoutersService.DeleteNamedSet` is not available in Google Cloud Dedicated in Germany. |
| `deleteRoutePolicy` | The method `compute.v1.RegionRoutersService.DeleteRoutePolicy` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.RegionRoutersService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getNamedSet` | The method `compute.v1.RegionRoutersService.GetNamedSet` is not available in Google Cloud Dedicated in Germany. |
| `getNatIpInfo` | The method `compute.v1.RegionRoutersService.GetNatIpInfo` is not available in Google Cloud Dedicated in Germany. |
| `getNatMappingInfo` | The method `compute.v1.RegionRoutersService.GetNatMappingInfo` is not available in Google Cloud Dedicated in Germany. |
| `getRoutePolicy` | The method `compute.v1.RegionRoutersService.GetRoutePolicy` is not available in Google Cloud Dedicated in Germany. |
| `getRouterStatus` | The method `compute.v1.RegionRoutersService.GetRouterStatus` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.RegionRoutersService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.RegionRoutersService.List` is not available in Google Cloud Dedicated in Germany. |
| `listBgpRoutes` | The method `compute.v1.RegionRoutersService.ListBgpRoutes` is not available in Google Cloud Dedicated in Germany. |
| `listNamedSets` | The method `compute.v1.RegionRoutersService.ListNamedSets` is not available in Google Cloud Dedicated in Germany. |
| `listRoutePolicies` | The method `compute.v1.RegionRoutersService.ListRoutePolicies` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.RegionRoutersService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `patchNamedSet` | The method `compute.v1.RegionRoutersService.PatchNamedSet` is not available in Google Cloud Dedicated in Germany. |
| `patchRoutePolicy` | The method `compute.v1.RegionRoutersService.PatchRoutePolicy` is not available in Google Cloud Dedicated in Germany. |
| `preview` | The method `compute.v1.RegionRoutersService.Preview` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.v1.RegionRoutersService.Update` is not available in Google Cloud Dedicated in Germany. |
| `updateNamedSet` | The method `compute.v1.RegionRoutersService.UpdateNamedSet` is not available in Google Cloud Dedicated in Germany. |
| `updateRoutePolicy` | The method `compute.v1.RegionRoutersService.UpdateRoutePolicy` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.routes](/compute/docs/reference/rest/v1/routes)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/routes/{route}` Deletes the specified Route resource. |
| `get` | `GET /compute/v1/projects/{project}/global/routes/{route}` Returns the specified Route resource. |
| `insert` | `POST /compute/v1/projects/{project}/global/routes` Creates a Route resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/routes` Retrieves the list of Route resources available to the specified project. |
| `testIamPermissions` | The method `compute.v1.RoutesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.securityPolicies](/compute/docs/reference/rest/v1/securityPolicies)

| Methods | |
| --- | --- |
| `addRule` | `POST /compute/v1/projects/{project}/global/securityPolicies/{securityPolicy}/addRule` Inserts a rule into a security policy. |
| `delete` | `DELETE /compute/v1/projects/{project}/global/securityPolicies/{securityPolicy}` Deletes the specified policy. |
| `get` | `GET /compute/v1/projects/{project}/global/securityPolicies/{securityPolicy}` List all of the ordered rules present in a single specified policy. |
| `getRule` | `GET /compute/v1/projects/{project}/global/securityPolicies/{securityPolicy}/getRule` Gets a rule at the specified priority. |
| `insert` | `POST /compute/v1/projects/{project}/global/securityPolicies` Creates a new policy in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/securityPolicies` List all the policies that have been configured for the specified project. |
| `listPreconfiguredExpressionSets` | `GET /compute/v1/projects/{project}/global/securityPolicies/listPreconfiguredExpressionSets` Gets the current list of preconfigured Web Application Firewall (WAF) expressions. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/securityPolicies/{securityPolicy}` Patches the specified policy with the data included in the request. |
| `patchRule` | `POST /compute/v1/projects/{project}/global/securityPolicies/{securityPolicy}/patchRule` Patches a rule at the specified priority. |
| `removeRule` | `POST /compute/v1/projects/{project}/global/securityPolicies/{securityPolicy}/removeRule` Deletes a rule at the specified priority. |
| `aggregatedList` | The method `compute.v1.SecurityPoliciesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.v1.SecurityPoliciesService.SetLabels` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.serviceAttachments](/compute/docs/reference/rest/v1/serviceAttachments)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.v1.ServiceAttachmentsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.ServiceAttachmentsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.ServiceAttachmentsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.ServiceAttachmentsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.ServiceAttachmentsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.ServiceAttachmentsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.ServiceAttachmentsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.ServiceAttachmentsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.ServiceAttachmentsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.snapshotSettings](/compute/docs/reference/rest/v1/snapshotSettings)

| Methods | |
| --- | --- |
| `get` | The method `compute.v1.SnapshotSettingsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.SnapshotSettingsService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.snapshots](/compute/docs/reference/rest/v1/snapshots)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/snapshots/{snapshot}` Deletes the specified Snapshot resource. |
| `get` | `GET /compute/v1/projects/{project}/global/snapshots/{snapshot}` Returns the specified Snapshot resource. |
| `list` | `GET /compute/v1/projects/{project}/global/snapshots` Retrieves the list of Snapshot resources contained within the specified project. |
| `setLabels` | `POST /compute/v1/projects/{project}/global/snapshots/{resource}/setLabels` Sets the labels on a snapshot. |
| `getIamPolicy` | The method `compute.v1.SnapshotsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.SnapshotsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.SnapshotsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.SnapshotsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `updateKmsKey` | The method `compute.v1.SnapshotsService.UpdateKmsKey` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.sslCertificates](/compute/docs/reference/rest/v1/sslCertificates)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/sslCertificates` Retrieves the list of all SslCertificate resources, regional and global, available to the specified project. |
| `delete` | `DELETE /compute/v1/projects/{project}/global/sslCertificates/{sslCertificate}` Deletes the specified SslCertificate resource. |
| `get` | `GET /compute/v1/projects/{project}/global/sslCertificates/{sslCertificate}` Returns the specified SslCertificate resource. |
| `insert` | `POST /compute/v1/projects/{project}/global/sslCertificates` Creates a SslCertificate resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/sslCertificates` Retrieves the list of SslCertificate resources available to the specified project. |

## REST Resource: [v1.sslPolicies](/compute/docs/reference/rest/v1/sslPolicies)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/sslPolicies/{sslPolicy}` Deletes the specified SSL policy. |
| `get` | `GET /compute/v1/projects/{project}/global/sslPolicies/{sslPolicy}` Lists all of the ordered rules present in a single specified policy. |
| `insert` | `POST /compute/v1/projects/{project}/global/sslPolicies` Returns the specified SSL policy resource. |
| `list` | `GET /compute/v1/projects/{project}/global/sslPolicies` Lists all the SSL policies that have been configured for the specified project. |
| `listAvailableFeatures` | `GET /compute/v1/projects/{project}/global/sslPolicies/listAvailableFeatures` Lists all features that can be specified in the SSL policy when using custom profile. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/sslPolicies/{sslPolicy}` Patches the specified SSL policy with the data included in the request. |
| `aggregatedList` | The method `compute.v1.SslPoliciesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.storagePoolTypes](/compute/docs/reference/rest/v1/storagePoolTypes)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.v1.StoragePoolTypesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.StoragePoolTypesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.StoragePoolTypesService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.storagePools](/compute/docs/reference/rest/v1/storagePools)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.v1.StoragePoolsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.v1.StoragePoolsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.StoragePoolsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.v1.StoragePoolsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.StoragePoolsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.StoragePoolsService.List` is not available in Google Cloud Dedicated in Germany. |
| `listDisks` | The method `compute.v1.StoragePoolsService.ListDisks` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.StoragePoolsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.StoragePoolsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.v1.StoragePoolsService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.subnetworks](/compute/docs/reference/rest/v1/subnetworks)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/subnetworks` Retrieves an aggregated list of subnetworks. |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/subnetworks/{subnetwork}` Deletes the specified subnetwork. |
| `expandIpCidrRange` | `POST /compute/v1/projects/{project}/regions/{region}/subnetworks/{subnetwork}/expandIpCidrRange` Expands the IP CIDR range of the subnetwork to a specified value. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/subnetworks/{subnetwork}` Returns the specified subnetwork. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/subnetworks` Creates a subnetwork in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/subnetworks` Retrieves a list of subnetworks available to the specified project. |
| `listUsable` | `GET /compute/v1/projects/{project}/aggregated/subnetworks/listUsable` Retrieves an aggregated list of all usable subnetworks in the project. |
| `patch` | `PATCH /compute/v1/projects/{project}/regions/{region}/subnetworks/{subnetwork}` Patches the specified subnetwork with the data included in the request. |
| `setPrivateIpGoogleAccess` | `POST /compute/v1/projects/{project}/regions/{region}/subnetworks/{subnetwork}/setPrivateIpGoogleAccess` Set whether VMs in this subnet can access Google Cloud Dedicated services without assigning external IP addresses through Private Google Cloud Dedicated Access. |
| `getIamPolicy` | The method `compute.v1.SubnetworksService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.v1.SubnetworksService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.SubnetworksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.targetGrpcProxies](/compute/docs/reference/rest/v1/targetGrpcProxies)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/targetGrpcProxies/{targetGrpcProxy}` Deletes the specified TargetGrpcProxy in the given scope |
| `get` | `GET /compute/v1/projects/{project}/global/targetGrpcProxies/{targetGrpcProxy}` Returns the specified TargetGrpcProxy resource in the given scope. |
| `insert` | `POST /compute/v1/projects/{project}/global/targetGrpcProxies` Creates a TargetGrpcProxy in the specified project in the given scope using the parameters that are included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/targetGrpcProxies` Lists the TargetGrpcProxies for a project in the given scope. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/targetGrpcProxies/{targetGrpcProxy}` Patches the specified TargetGrpcProxy resource with the data included in the request. |

## REST Resource: [v1.targetHttpProxies](/compute/docs/reference/rest/v1/targetHttpProxies)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/targetHttpProxies` Retrieves the list of all TargetHttpProxy resources, regional and global, available to the specified project. |
| `delete` | `DELETE /compute/v1/projects/{project}/global/targetHttpProxies/{targetHttpProxy}` Deletes the specified TargetHttpProxy resource. |
| `get` | `GET /compute/v1/projects/{project}/global/targetHttpProxies/{targetHttpProxy}` Returns the specified TargetHttpProxy resource. |
| `insert` | `POST /compute/v1/projects/{project}/global/targetHttpProxies` Creates a TargetHttpProxy resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/targetHttpProxies` Retrieves the list of TargetHttpProxy resources available to the specified project. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/targetHttpProxies/{targetHttpProxy}` Patches the specified TargetHttpProxy resource with the data included in the request. |
| `setUrlMap` | `POST /compute/v1/projects/{project}/targetHttpProxies/{targetHttpProxy}/setUrlMap` Changes the URL map for TargetHttpProxy. |

## REST Resource: [v1.targetHttpsProxies](/compute/docs/reference/rest/v1/targetHttpsProxies)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/targetHttpsProxies` Retrieves the list of all TargetHttpsProxy resources, regional and global, available to the specified project. |
| `delete` | `DELETE /compute/v1/projects/{project}/global/targetHttpsProxies/{targetHttpsProxy}` Deletes the specified TargetHttpsProxy resource. |
| `get` | `GET /compute/v1/projects/{project}/global/targetHttpsProxies/{targetHttpsProxy}` Returns the specified TargetHttpsProxy resource. |
| `insert` | `POST /compute/v1/projects/{project}/global/targetHttpsProxies` Creates a TargetHttpsProxy resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/targetHttpsProxies` Retrieves the list of TargetHttpsProxy resources available to the specified project. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/targetHttpsProxies/{targetHttpsProxy}` Patches the specified TargetHttpsProxy resource with the data included in the request. |
| `setQuicOverride` | `POST /compute/v1/projects/{project}/global/targetHttpsProxies/{targetHttpsProxy}/setQuicOverride` Sets the QUIC override policy for TargetHttpsProxy. |
| `setSslCertificates` | `POST /compute/v1/projects/{project}/targetHttpsProxies/{targetHttpsProxy}/setSslCertificates` Replaces SslCertificates for TargetHttpsProxy. |
| `setSslPolicy` | `POST /compute/v1/projects/{project}/global/targetHttpsProxies/{targetHttpsProxy}/setSslPolicy` Sets the SSL policy for TargetHttpsProxy. |
| `setUrlMap` | `POST /compute/v1/projects/{project}/targetHttpsProxies/{targetHttpsProxy}/setUrlMap` Changes the URL map for TargetHttpsProxy. |
| `setCertificateMap` | The method `compute.v1.TargetHttpsProxiesService.SetCertificateMap` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.targetInstances](/compute/docs/reference/rest/v1/targetInstances)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/targetInstances` Retrieves an aggregated list of target instances. |
| `delete` | `DELETE /compute/v1/projects/{project}/zones/{zone}/targetInstances/{targetInstance}` Deletes the specified TargetInstance resource. |
| `get` | `GET /compute/v1/projects/{project}/zones/{zone}/targetInstances/{targetInstance}` Returns the specified TargetInstance resource. |
| `insert` | `POST /compute/v1/projects/{project}/zones/{zone}/targetInstances` Creates a TargetInstance resource in the specified project and zone using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/zones/{zone}/targetInstances` Retrieves a list of TargetInstance resources available to the specified project and zone. |
| `setSecurityPolicy` | The method `compute.v1.TargetInstancesService.SetSecurityPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.TargetInstancesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.targetPools](/compute/docs/reference/rest/v1/targetPools)

| Methods | |
| --- | --- |
| `addHealthCheck` | `POST /compute/v1/projects/{project}/regions/{region}/targetPools/{targetPool}/addHealthCheck` Adds health check URLs to a target pool. |
| `addInstance` | `POST /compute/v1/projects/{project}/regions/{region}/targetPools/{targetPool}/addInstance` Adds an instance to a target pool. |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/targetPools` Retrieves an aggregated list of target pools. |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/targetPools/{targetPool}` Deletes the specified target pool. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/targetPools/{targetPool}` Returns the specified target pool. |
| `getHealth` | `POST /compute/v1/projects/{project}/regions/{region}/targetPools/{targetPool}/getHealth` Gets the most recent health check results for each IP for the instance that is referenced by the given target pool. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/targetPools` Creates a target pool in the specified project and region using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/targetPools` Retrieves a list of target pools available to the specified project and region. |
| `removeHealthCheck` | `POST /compute/v1/projects/{project}/regions/{region}/targetPools/{targetPool}/removeHealthCheck` Removes health check URL from a target pool. |
| `removeInstance` | `POST /compute/v1/projects/{project}/regions/{region}/targetPools/{targetPool}/removeInstance` Removes instance URL from a target pool. |
| `setBackup` | `POST /compute/v1/projects/{project}/regions/{region}/targetPools/{targetPool}/setBackup` Changes a backup target pool's configurations. |
| `setSecurityPolicy` | The method `compute.v1.TargetPoolsService.SetSecurityPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.TargetPoolsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.targetSslProxies](/compute/docs/reference/rest/v1/targetSslProxies)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/targetSslProxies/{targetSslProxy}` Deletes the specified TargetSslProxy resource. |
| `get` | `GET /compute/v1/projects/{project}/global/targetSslProxies/{targetSslProxy}` Returns the specified TargetSslProxy resource. |
| `insert` | `POST /compute/v1/projects/{project}/global/targetSslProxies` Creates a TargetSslProxy resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/targetSslProxies` Retrieves the list of `TargetSslProxy` resources available to the specified project. |
| `setBackendService` | `POST /compute/v1/projects/{project}/global/targetSslProxies/{targetSslProxy}/setBackendService` Changes the BackendService for TargetSslProxy. |
| `setProxyHeader` | `POST /compute/v1/projects/{project}/global/targetSslProxies/{targetSslProxy}/setProxyHeader` Changes the ProxyHeaderType for TargetSslProxy. |
| `setSslCertificates` | `POST /compute/v1/projects/{project}/global/targetSslProxies/{targetSslProxy}/setSslCertificates` Changes SslCertificates for TargetSslProxy. |
| `setSslPolicy` | `POST /compute/v1/projects/{project}/global/targetSslProxies/{targetSslProxy}/setSslPolicy` Sets the SSL policy for TargetSslProxy. |
| `setCertificateMap` | The method `compute.v1.TargetSslProxiesService.SetCertificateMap` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.TargetSslProxiesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.targetTcpProxies](/compute/docs/reference/rest/v1/targetTcpProxies)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/global/targetTcpProxies/{targetTcpProxy}` Deletes the specified TargetTcpProxy resource. |
| `get` | `GET /compute/v1/projects/{project}/global/targetTcpProxies/{targetTcpProxy}` Returns the specified TargetTcpProxy resource. |
| `insert` | `POST /compute/v1/projects/{project}/global/targetTcpProxies` Creates a TargetTcpProxy resource in the specified project using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/global/targetTcpProxies` Retrieves the list of `TargetTcpProxy` resources available to the specified project. |
| `setBackendService` | `POST /compute/v1/projects/{project}/global/targetTcpProxies/{targetTcpProxy}/setBackendService` Changes the BackendService for TargetTcpProxy. |
| `setProxyHeader` | `POST /compute/v1/projects/{project}/global/targetTcpProxies/{targetTcpProxy}/setProxyHeader` Changes the ProxyHeaderType for TargetTcpProxy. |
| `aggregatedList` | The method `compute.v1.TargetTcpProxiesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.v1.TargetTcpProxiesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.targetVpnGateways](/compute/docs/reference/rest/v1/targetVpnGateways)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/targetVpnGateways` Retrieves an aggregated list of target VPN gateways. |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/targetVpnGateways/{targetVpnGateway}` Deletes the specified target VPN gateway. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/targetVpnGateways/{targetVpnGateway}` Returns the specified target VPN gateway. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/targetVpnGateways` Creates a target VPN gateway in the specified project and region using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/targetVpnGateways` Retrieves a list of target VPN gateways available to the specified project and region. |
| `setLabels` | The method `compute.v1.TargetVpnGatewaysService.SetLabels` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.urlMaps](/compute/docs/reference/rest/v1/urlMaps)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/urlMaps` Retrieves the list of all UrlMap resources, regional and global, available to the specified project. |
| `delete` | `DELETE /compute/v1/projects/{project}/global/urlMaps/{urlMap}` Deletes the specified UrlMap resource. |
| `get` | `GET /compute/v1/projects/{project}/global/urlMaps/{urlMap}` Returns the specified UrlMap resource. |
| `insert` | `POST /compute/v1/projects/{project}/global/urlMaps` Creates a UrlMap resource in the specified project using the data included in the request. |
| `invalidateCache` | `POST /compute/v1/projects/{project}/global/urlMaps/{urlMap}/invalidateCache` Initiates a cache invalidation operation, invalidating the specified path, scoped to the specified UrlMap. |
| `list` | `GET /compute/v1/projects/{project}/global/urlMaps` Retrieves the list of UrlMap resources available to the specified project. |
| `patch` | `PATCH /compute/v1/projects/{project}/global/urlMaps/{urlMap}` Patches the specified UrlMap resource with the data included in the request. |
| `update` | `PUT /compute/v1/projects/{project}/global/urlMaps/{urlMap}` Updates the specified UrlMap resource with the data included in the request. |
| `validate` | `POST /compute/v1/projects/{project}/global/urlMaps/{urlMap}/validate` Runs static validation for the UrlMap. |
| `testIamPermissions` | The method `compute.v1.UrlMapsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.vpnGateways](/compute/docs/reference/rest/v1/vpnGateways)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/vpnGateways` Retrieves an aggregated list of VPN gateways. |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/vpnGateways/{vpnGateway}` Deletes the specified VPN gateway. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/vpnGateways/{vpnGateway}` Returns the specified VPN gateway. |
| `getStatus` | `GET /compute/v1/projects/{project}/regions/{region}/vpnGateways/{vpnGateway}/getStatus` Returns the status for the specified VPN gateway. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/vpnGateways` Creates a VPN gateway in the specified project and region using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/vpnGateways` Retrieves a list of VPN gateways available to the specified project and region. |
| `setLabels` | `POST /compute/v1/projects/{project}/regions/{region}/vpnGateways/{resource}/setLabels` Sets the labels on a VpnGateway. |
| `testIamPermissions` | The method `compute.v1.VpnGatewaysService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.vpnTunnels](/compute/docs/reference/rest/v1/vpnTunnels)

| Methods | |
| --- | --- |
| `aggregatedList` | `GET /compute/v1/projects/{project}/aggregated/vpnTunnels` Retrieves an aggregated list of VPN tunnels. |
| `delete` | `DELETE /compute/v1/projects/{project}/regions/{region}/vpnTunnels/{vpnTunnel}` Deletes the specified VpnTunnel resource. |
| `get` | `GET /compute/v1/projects/{project}/regions/{region}/vpnTunnels/{vpnTunnel}` Returns the specified VpnTunnel resource. |
| `insert` | `POST /compute/v1/projects/{project}/regions/{region}/vpnTunnels` Creates a VpnTunnel resource in the specified project and region using the data included in the request. |
| `list` | `GET /compute/v1/projects/{project}/regions/{region}/vpnTunnels` Retrieves a list of VpnTunnel resources contained in the specified project and region. |
| `setLabels` | The method `compute.v1.VpnTunnelsService.SetLabels` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.wireGroups](/compute/docs/reference/rest/v1/wireGroups)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.WireGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.WireGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.WireGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.WireGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.v1.WireGroupsService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.zoneOperations](/compute/docs/reference/rest/v1/zoneOperations)

| Methods | |
| --- | --- |
| `delete` | `DELETE /compute/v1/projects/{project}/zones/{zone}/operations/{operation}` Deletes the specified zone-specific Operations resource. |
| `get` | `GET /compute/v1/projects/{project}/zones/{zone}/operations/{operation}` Retrieves the specified zone-specific Operations resource. |
| `list` | `GET /compute/v1/projects/{project}/zones/{zone}/operations` Retrieves a list of Operation resources contained within the specified zone. |
| `wait` | `POST /compute/v1/projects/{project}/zones/{zone}/operations/{operation}/wait` Waits for the specified Operation resource to return as `DONE` or for the request to approach the 2 minute deadline, and retrieves the specified Operation resource. |

## REST Resource: [v1.zoneVmExtensionPolicies](/compute/docs/reference/rest/v1/zoneVmExtensionPolicies)

| Methods | |
| --- | --- |
| `delete` | The method `compute.v1.ZoneVmExtensionPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.v1.ZoneVmExtensionPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.v1.ZoneVmExtensionPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.v1.ZoneVmExtensionPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.v1.ZoneVmExtensionPoliciesService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.zones](/compute/docs/reference/rest/v1/zones)

| Methods | |
| --- | --- |
| `get` | `GET /compute/v1/projects/{project}/zones/{zone}` Returns the specified Zone resource. |
| `list` | `GET /compute/v1/projects/{project}/zones` Retrieves the list of Zone resources available to the specified project. |

## REST Resource: [beta.acceleratorTypes](/compute/docs/reference/rest/beta/acceleratorTypes)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.AcceleratorTypesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.AcceleratorTypesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.AcceleratorTypesService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.addresses](/compute/docs/reference/rest/beta/addresses)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.RegionAddressesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RegionAddressesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionAddressesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionAddressesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionAddressesService.List` is not available in Google Cloud Dedicated in Germany. |
| `move` | The method `compute.beta.RegionAddressesService.Move` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.RegionAddressesService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionAddressesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.advice](/compute/docs/reference/rest/beta/advice)

| Methods | |
| --- | --- |
| `calendarMode` | The method `compute.beta.AdviceService.CalendarMode` is not available in Google Cloud Dedicated in Germany. |
| `calendarModeExtension` | The method `compute.beta.AdviceService.CalendarModeExtension` is not available in Google Cloud Dedicated in Germany. |
| `capacity` | The method `compute.beta.AdviceService.Capacity` is not available in Google Cloud Dedicated in Germany. |
| `capacityHistory` | The method `compute.beta.AdviceService.CapacityHistory` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.autoscalers](/compute/docs/reference/rest/beta/autoscalers)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.AutoscalersService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.AutoscalersService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.AutoscalersService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.AutoscalersService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.AutoscalersService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.AutoscalersService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.AutoscalersService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.AutoscalersService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.backendBuckets](/compute/docs/reference/rest/beta/backendBuckets)

| Methods | |
| --- | --- |
| `addSignedUrlKey` | The method `compute.beta.BackendBucketsService.AddSignedUrlKey` is not available in Google Cloud Dedicated in Germany. |
| `aggregatedList` | The method `compute.beta.BackendBucketsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.BackendBucketsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `deleteSignedUrlKey` | The method `compute.beta.BackendBucketsService.DeleteSignedUrlKey` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.BackendBucketsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.BackendBucketsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.BackendBucketsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.BackendBucketsService.List` is not available in Google Cloud Dedicated in Germany. |
| `listUsable` | The method `compute.beta.BackendBucketsService.ListUsable` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.BackendBucketsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setEdgeSecurityPolicy` | The method `compute.beta.BackendBucketsService.SetEdgeSecurityPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.BackendBucketsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.BackendBucketsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.BackendBucketsService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.backendServices](/compute/docs/reference/rest/beta/backendServices)

| Methods | |
| --- | --- |
| `addSignedUrlKey` | The method `compute.beta.BackendServicesService.AddSignedUrlKey` is not available in Google Cloud Dedicated in Germany. |
| `aggregatedList` | The method `compute.beta.BackendServicesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.BackendServicesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `deleteSignedUrlKey` | The method `compute.beta.BackendServicesService.DeleteSignedUrlKey` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.BackendServicesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getEffectiveSecurityPolicies` | The method `compute.beta.BackendServicesService.GetEffectiveSecurityPolicies` is not available in Google Cloud Dedicated in Germany. |
| `getHealth` | The method `compute.beta.BackendServicesService.GetHealth` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.BackendServicesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.BackendServicesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.BackendServicesService.List` is not available in Google Cloud Dedicated in Germany. |
| `listUsable` | The method `compute.beta.BackendServicesService.ListUsable` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.BackendServicesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setEdgeSecurityPolicy` | The method `compute.beta.BackendServicesService.SetEdgeSecurityPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.BackendServicesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setSecurityPolicy` | The method `compute.beta.BackendServicesService.SetSecurityPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.BackendServicesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.BackendServicesService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.crossSiteNetworks](/compute/docs/reference/rest/beta/crossSiteNetworks)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.CrossSiteNetworksService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.CrossSiteNetworksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.CrossSiteNetworksService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.CrossSiteNetworksService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.CrossSiteNetworksService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.dhcpOptionsConfigs](/compute/docs/reference/rest/beta/dhcpOptionsConfigs)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.DhcpOptionsConfigsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.DhcpOptionsConfigsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.DhcpOptionsConfigsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.DhcpOptionsConfigsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.DhcpOptionsConfigsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.DhcpOptionsConfigsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.diskSettings](/compute/docs/reference/rest/beta/diskSettings)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.DiskSettingsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.DiskSettingsService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.diskTypes](/compute/docs/reference/rest/beta/diskTypes)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.DiskTypesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.DiskTypesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.DiskTypesService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.disks](/compute/docs/reference/rest/beta/disks)

| Methods | |
| --- | --- |
| `addResourcePolicies` | The method `compute.beta.DisksService.AddResourcePolicies` is not available in Google Cloud Dedicated in Germany. |
| `aggregatedList` | The method `compute.beta.DisksService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `bulkInsert` | The method `compute.beta.DisksService.BulkInsert` is not available in Google Cloud Dedicated in Germany. |
| `bulkSetLabels` | The method `compute.beta.DisksService.BulkSetLabels` is not available in Google Cloud Dedicated in Germany. |
| `createSnapshot` | The method `compute.beta.DisksService.CreateSnapshot` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.DisksService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.DisksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.DisksService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.DisksService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.DisksService.List` is not available in Google Cloud Dedicated in Germany. |
| `removeResourcePolicies` | The method `compute.beta.DisksService.RemoveResourcePolicies` is not available in Google Cloud Dedicated in Germany. |
| `resize` | The method `compute.beta.DisksService.Resize` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.DisksService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.DisksService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `startAsyncReplication` | The method `compute.beta.DisksService.StartAsyncReplication` is not available in Google Cloud Dedicated in Germany. |
| `stopAsyncReplication` | The method `compute.beta.DisksService.StopAsyncReplication` is not available in Google Cloud Dedicated in Germany. |
| `stopGroupAsyncReplication` | The method `compute.beta.DisksService.StopGroupAsyncReplication` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.DisksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.DisksService.Update` is not available in Google Cloud Dedicated in Germany. |
| `updateKmsKey` | The method `compute.beta.DisksService.UpdateKmsKey` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.externalVpnGateways](/compute/docs/reference/rest/beta/externalVpnGateways)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.ExternalVpnGatewaysService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.ExternalVpnGatewaysService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.ExternalVpnGatewaysService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.ExternalVpnGatewaysService.List` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.ExternalVpnGatewaysService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.ExternalVpnGatewaysService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.firewallPolicies](/compute/docs/reference/rest/beta/firewallPolicies)

| Methods | |
| --- | --- |
| `addAssociation` | The method `compute.beta.FirewallPoliciesService.AddAssociation` is not available in Google Cloud Dedicated in Germany. |
| `addPacketMirroringRule` | The method `compute.beta.FirewallPoliciesService.AddPacketMirroringRule` is not available in Google Cloud Dedicated in Germany. |
| `addRule` | The method `compute.beta.FirewallPoliciesService.AddRule` is not available in Google Cloud Dedicated in Germany. |
| `cloneRules` | The method `compute.beta.FirewallPoliciesService.CloneRules` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.FirewallPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.FirewallPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getAssociation` | The method `compute.beta.FirewallPoliciesService.GetAssociation` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.FirewallPoliciesService.GetOrganizationPolicy` is not available in Google Cloud Dedicated in Germany. |
| `getPacketMirroringRule` | The method `compute.beta.FirewallPoliciesService.GetPacketMirroringRule` is not available in Google Cloud Dedicated in Germany. |
| `getRule` | The method `compute.beta.FirewallPoliciesService.GetRule` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.FirewallPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.FirewallPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `listAssociations` | The method `compute.beta.FirewallPoliciesService.ListAssociations` is not available in Google Cloud Dedicated in Germany. |
| `move` | The method `compute.beta.FirewallPoliciesService.Move` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.FirewallPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `patchPacketMirroringRule` | The method `compute.beta.FirewallPoliciesService.PatchPacketMirroringRule` is not available in Google Cloud Dedicated in Germany. |
| `patchRule` | The method `compute.beta.FirewallPoliciesService.PatchRule` is not available in Google Cloud Dedicated in Germany. |
| `removeAssociation` | The method `compute.beta.FirewallPoliciesService.RemoveAssociation` is not available in Google Cloud Dedicated in Germany. |
| `removePacketMirroringRule` | The method `compute.beta.FirewallPoliciesService.RemovePacketMirroringRule` is not available in Google Cloud Dedicated in Germany. |
| `removeRule` | The method `compute.beta.FirewallPoliciesService.RemoveRule` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.FirewallPoliciesService.SetOrganizationPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.FirewallPoliciesService.TestOrganizationPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.firewalls](/compute/docs/reference/rest/beta/firewalls)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.FirewallsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.FirewallsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.FirewallsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.FirewallsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.FirewallsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.FirewallsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.FirewallsService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.forwardingRules](/compute/docs/reference/rest/beta/forwardingRules)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.RegionForwardingRulesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RegionForwardingRulesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionForwardingRulesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionForwardingRulesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionForwardingRulesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionForwardingRulesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.RegionForwardingRulesService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `setTarget` | The method `compute.beta.RegionForwardingRulesService.SetTarget` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionForwardingRulesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.futureReservations](/compute/docs/reference/rest/beta/futureReservations)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.FutureReservationsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `cancel` | The method `compute.beta.FutureReservationsService.Cancel` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.FutureReservationsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.FutureReservationsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.FutureReservationsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.FutureReservationsService.List` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.FutureReservationsService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.globalAddresses](/compute/docs/reference/rest/beta/globalAddresses)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.GlobalAddressesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.GlobalAddressesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.GlobalAddressesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.GlobalAddressesService.List` is not available in Google Cloud Dedicated in Germany. |
| `move` | The method `compute.beta.GlobalAddressesService.Move` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.GlobalAddressesService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.GlobalAddressesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.globalForwardingRules](/compute/docs/reference/rest/beta/globalForwardingRules)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.GlobalForwardingRulesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.GlobalForwardingRulesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.GlobalForwardingRulesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.GlobalForwardingRulesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.GlobalForwardingRulesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.GlobalForwardingRulesService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `setTarget` | The method `compute.beta.GlobalForwardingRulesService.SetTarget` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.GlobalForwardingRulesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.globalFrontendSettings](/compute/docs/reference/rest/beta/globalFrontendSettings)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.GlobalFrontendSettingsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.GlobalFrontendSettingsService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.globalNetworkEndpointGroups](/compute/docs/reference/rest/beta/globalNetworkEndpointGroups)

| Methods | |
| --- | --- |
| `attachNetworkEndpoints` | The method `compute.beta.GlobalNetworkEndpointGroupsService.AttachNetworkEndpoints` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.GlobalNetworkEndpointGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `detachNetworkEndpoints` | The method `compute.beta.GlobalNetworkEndpointGroupsService.DetachNetworkEndpoints` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.GlobalNetworkEndpointGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.GlobalNetworkEndpointGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.GlobalNetworkEndpointGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `listNetworkEndpoints` | The method `compute.beta.GlobalNetworkEndpointGroupsService.ListNetworkEndpoints` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.globalOperations](/compute/docs/reference/rest/beta/globalOperations)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.GlobalOperationsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.GlobalOperationsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.GlobalOperationsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.GlobalOperationsService.List` is not available in Google Cloud Dedicated in Germany. |
| `wait` | The method `compute.beta.GlobalOperationsService.Wait` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.globalOrganizationOperations](/compute/docs/reference/rest/beta/globalOrganizationOperations)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.GlobalOrganizationOperationsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.GlobalOrganizationOperationsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.GlobalOrganizationOperationsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.globalPublicDelegatedPrefixes](/compute/docs/reference/rest/beta/globalPublicDelegatedPrefixes)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.GlobalPublicDelegatedPrefixesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.GlobalPublicDelegatedPrefixesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.GlobalPublicDelegatedPrefixesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.GlobalPublicDelegatedPrefixesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.GlobalPublicDelegatedPrefixesService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.globalVmExtensionPolicies](/compute/docs/reference/rest/beta/globalVmExtensionPolicies)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.GlobalVmExtensionPoliciesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.GlobalVmExtensionPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.GlobalVmExtensionPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.GlobalVmExtensionPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.GlobalVmExtensionPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.GlobalVmExtensionPoliciesService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.healthChecks](/compute/docs/reference/rest/beta/healthChecks)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.HealthChecksService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.HealthChecksService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.HealthChecksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.HealthChecksService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.HealthChecksService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.HealthChecksService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.HealthChecksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.HealthChecksService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.hosts](/compute/docs/reference/rest/beta/hosts)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.HostsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getVersion` | The method `compute.beta.HostsService.GetVersion` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.HostsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.httpHealthChecks](/compute/docs/reference/rest/beta/httpHealthChecks)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.HttpHealthChecksService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.HttpHealthChecksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.HttpHealthChecksService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.HttpHealthChecksService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.HttpHealthChecksService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.HttpHealthChecksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.HttpHealthChecksService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.httpsHealthChecks](/compute/docs/reference/rest/beta/httpsHealthChecks)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.HttpsHealthChecksService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.HttpsHealthChecksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.HttpsHealthChecksService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.HttpsHealthChecksService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.HttpsHealthChecksService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.HttpsHealthChecksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.HttpsHealthChecksService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.imageFamilyViews](/compute/docs/reference/rest/beta/imageFamilyViews)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.ImageFamilyViewsService.Get` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.imageViews](/compute/docs/reference/rest/beta/imageViews)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.ImageViewsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.ImageViewsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.images](/compute/docs/reference/rest/beta/images)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.ImagesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `deprecate` | The method `compute.beta.ImagesService.Deprecate` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.ImagesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getFromFamily` | The method `compute.beta.ImagesService.GetFromFamily` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.ImagesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.ImagesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.ImagesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.ImagesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.ImagesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.ImagesService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.ImagesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.instanceGroupManagerResizeRequests](/compute/docs/reference/rest/beta/instanceGroupManagerResizeRequests)

| Methods | |
| --- | --- |
| `cancel` | The method `compute.beta.InstanceGroupManagerResizeRequestsService.Cancel` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.InstanceGroupManagerResizeRequestsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.InstanceGroupManagerResizeRequestsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.InstanceGroupManagerResizeRequestsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.InstanceGroupManagerResizeRequestsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.instanceGroupManagers](/compute/docs/reference/rest/beta/instanceGroupManagers)

| Methods | |
| --- | --- |
| `abandonInstances` | The method `compute.beta.InstanceGroupManagersService.AbandonInstances` is not available in Google Cloud Dedicated in Germany. |
| `aggregatedList` | The method `compute.beta.InstanceGroupManagersService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `applyUpdatesToInstances` | The method `compute.beta.InstanceGroupManagersService.ApplyUpdatesToInstances` is not available in Google Cloud Dedicated in Germany. |
| `configureAcceleratorTopologies` | The method `compute.beta.InstanceGroupManagersService.ConfigureAcceleratorTopologies` is not available in Google Cloud Dedicated in Germany. |
| `createInstances` | The method `compute.beta.InstanceGroupManagersService.CreateInstances` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.InstanceGroupManagersService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `deleteInstances` | The method `compute.beta.InstanceGroupManagersService.DeleteInstances` is not available in Google Cloud Dedicated in Germany. |
| `deletePerInstanceConfigs` | The method `compute.beta.InstanceGroupManagersService.DeletePerInstanceConfigs` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.InstanceGroupManagersService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getAvailableAcceleratorTopologies` | The method `compute.beta.InstanceGroupManagersService.GetAvailableAcceleratorTopologies` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.InstanceGroupManagersService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.InstanceGroupManagersService.List` is not available in Google Cloud Dedicated in Germany. |
| `listErrors` | The method `compute.beta.InstanceGroupManagersService.ListErrors` is not available in Google Cloud Dedicated in Germany. |
| `listManagedInstances` | The method `compute.beta.InstanceGroupManagersService.ListManagedInstances` is not available in Google Cloud Dedicated in Germany. |
| `listPerInstanceConfigs` | The method `compute.beta.InstanceGroupManagersService.ListPerInstanceConfigs` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.InstanceGroupManagersService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `patchPerInstanceConfigs` | The method `compute.beta.InstanceGroupManagersService.PatchPerInstanceConfigs` is not available in Google Cloud Dedicated in Germany. |
| `recreateInstances` | The method `compute.beta.InstanceGroupManagersService.RecreateInstances` is not available in Google Cloud Dedicated in Germany. |
| `resize` | The method `compute.beta.InstanceGroupManagersService.Resize` is not available in Google Cloud Dedicated in Germany. |
| `resizeAdvanced` | The method `compute.beta.InstanceGroupManagersService.ResizeAdvanced` is not available in Google Cloud Dedicated in Germany. |
| `resumeInstances` | The method `compute.beta.InstanceGroupManagersService.ResumeInstances` is not available in Google Cloud Dedicated in Germany. |
| `setAutoHealingPolicies **(deprecated)**` | The method `compute.beta.InstanceGroupManagersService.SetAutoHealingPolicies` is not available in Google Cloud Dedicated in Germany. |
| `setInstanceTemplate` | The method `compute.beta.InstanceGroupManagersService.SetInstanceTemplate` is not available in Google Cloud Dedicated in Germany. |
| `setTargetPools` | The method `compute.beta.InstanceGroupManagersService.SetTargetPools` is not available in Google Cloud Dedicated in Germany. |
| `startInstances` | The method `compute.beta.InstanceGroupManagersService.StartInstances` is not available in Google Cloud Dedicated in Germany. |
| `stopInstances` | The method `compute.beta.InstanceGroupManagersService.StopInstances` is not available in Google Cloud Dedicated in Germany. |
| `suspendInstances` | The method `compute.beta.InstanceGroupManagersService.SuspendInstances` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.InstanceGroupManagersService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.InstanceGroupManagersService.Update` is not available in Google Cloud Dedicated in Germany. |
| `updatePerInstanceConfigs` | The method `compute.beta.InstanceGroupManagersService.UpdatePerInstanceConfigs` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.instanceGroups](/compute/docs/reference/rest/beta/instanceGroups)

| Methods | |
| --- | --- |
| `addInstances` | The method `compute.beta.InstanceGroupsService.AddInstances` is not available in Google Cloud Dedicated in Germany. |
| `aggregatedList` | The method `compute.beta.InstanceGroupsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.InstanceGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.InstanceGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.InstanceGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.InstanceGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `listInstances` | The method `compute.beta.InstanceGroupsService.ListInstances` is not available in Google Cloud Dedicated in Germany. |
| `removeInstances` | The method `compute.beta.InstanceGroupsService.RemoveInstances` is not available in Google Cloud Dedicated in Germany. |
| `setNamedPorts` | The method `compute.beta.InstanceGroupsService.SetNamedPorts` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.InstanceGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.instanceSettings](/compute/docs/reference/rest/beta/instanceSettings)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.InstanceSettingsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.InstanceSettingsService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.instanceTemplates](/compute/docs/reference/rest/beta/instanceTemplates)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.InstanceTemplatesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.InstanceTemplatesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.InstanceTemplatesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.InstanceTemplatesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.InstanceTemplatesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.InstanceTemplatesService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.InstanceTemplatesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.InstanceTemplatesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.instances](/compute/docs/reference/rest/beta/instances)

| Methods | |
| --- | --- |
| `addAccessConfig` | The method `compute.beta.InstancesService.AddAccessConfig` is not available in Google Cloud Dedicated in Germany. |
| `addNetworkInterface` | The method `compute.beta.InstancesService.AddNetworkInterface` is not available in Google Cloud Dedicated in Germany. |
| `addResourcePolicies` | The method `compute.beta.InstancesService.AddResourcePolicies` is not available in Google Cloud Dedicated in Germany. |
| `aggregatedList` | The method `compute.beta.InstancesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `attachDisk` | The method `compute.beta.InstancesService.AttachDisk` is not available in Google Cloud Dedicated in Germany. |
| `bulkInsert` | The method `compute.beta.InstancesService.BulkInsert` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.InstancesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `deleteAccessConfig` | The method `compute.beta.InstancesService.DeleteAccessConfig` is not available in Google Cloud Dedicated in Germany. |
| `deleteNetworkInterface` | The method `compute.beta.InstancesService.DeleteNetworkInterface` is not available in Google Cloud Dedicated in Germany. |
| `detachDisk` | The method `compute.beta.InstancesService.DetachDisk` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.InstancesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getEffectiveFirewalls` | The method `compute.beta.InstancesService.GetEffectiveFirewalls` is not available in Google Cloud Dedicated in Germany. |
| `getGuestAttributes` | The method `compute.beta.InstancesService.GetGuestAttributes` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.InstancesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `getPartnerMetadata` | The method `compute.beta.InstancesService.GetPartnerMetadata` is not available in Google Cloud Dedicated in Germany. |
| `getScreenshot` | The method `compute.beta.InstancesService.GetScreenshot` is not available in Google Cloud Dedicated in Germany. |
| `getSerialPortOutput` | The method `compute.beta.InstancesService.GetSerialPortOutput` is not available in Google Cloud Dedicated in Germany. |
| `getShieldedInstanceIdentity` | The method `compute.beta.InstancesService.GetShieldedInstanceIdentity` is not available in Google Cloud Dedicated in Germany. |
| `getShieldedVmIdentity` | The method `compute.beta.InstancesService.GetShieldedVmIdentity` is not available in Google Cloud Dedicated in Germany. |
| `getVmExtensionState` | The method `compute.beta.InstancesService.GetVmExtensionState` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.InstancesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.InstancesService.List` is not available in Google Cloud Dedicated in Germany. |
| `listReferrers` | The method `compute.beta.InstancesService.ListReferrers` is not available in Google Cloud Dedicated in Germany. |
| `listVmExtensionStates` | The method `compute.beta.InstancesService.ListVmExtensionStates` is not available in Google Cloud Dedicated in Germany. |
| `patchPartnerMetadata` | The method `compute.beta.InstancesService.PatchPartnerMetadata` is not available in Google Cloud Dedicated in Germany. |
| `performMaintenance` | The method `compute.beta.InstancesService.PerformMaintenance` is not available in Google Cloud Dedicated in Germany. |
| `removeResourcePolicies` | The method `compute.beta.InstancesService.RemoveResourcePolicies` is not available in Google Cloud Dedicated in Germany. |
| `reportHostAsFaulty` | The method `compute.beta.InstancesService.ReportHostAsFaulty` is not available in Google Cloud Dedicated in Germany. |
| `reset` | The method `compute.beta.InstancesService.Reset` is not available in Google Cloud Dedicated in Germany. |
| `resume` | The method `compute.beta.InstancesService.Resume` is not available in Google Cloud Dedicated in Germany. |
| `sendDiagnosticInterrupt` | The method `compute.beta.InstancesService.SendDiagnosticInterrupt` is not available in Google Cloud Dedicated in Germany. |
| `setDeletionProtection` | The method `compute.beta.InstancesService.SetDeletionProtection` is not available in Google Cloud Dedicated in Germany. |
| `setDiskAutoDelete` | The method `compute.beta.InstancesService.SetDiskAutoDelete` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.InstancesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.InstancesService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `setMachineResources` | The method `compute.beta.InstancesService.SetMachineResources` is not available in Google Cloud Dedicated in Germany. |
| `setMachineType` | The method `compute.beta.InstancesService.SetMachineType` is not available in Google Cloud Dedicated in Germany. |
| `setMetadata` | The method `compute.beta.InstancesService.SetMetadata` is not available in Google Cloud Dedicated in Germany. |
| `setMinCpuPlatform` | The method `compute.beta.InstancesService.SetMinCpuPlatform` is not available in Google Cloud Dedicated in Germany. |
| `setName` | The method `compute.beta.InstancesService.SetName` is not available in Google Cloud Dedicated in Germany. |
| `setScheduling` | The method `compute.beta.InstancesService.SetScheduling` is not available in Google Cloud Dedicated in Germany. |
| `setSecurityPolicy` | The method `compute.beta.InstancesService.SetSecurityPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setServiceAccount` | The method `compute.beta.InstancesService.SetServiceAccount` is not available in Google Cloud Dedicated in Germany. |
| `setShieldedInstanceIntegrityPolicy` | The method `compute.beta.InstancesService.SetShieldedInstanceIntegrityPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setShieldedVmIntegrityPolicy` | The method `compute.beta.InstancesService.SetShieldedVmIntegrityPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setTags` | The method `compute.beta.InstancesService.SetTags` is not available in Google Cloud Dedicated in Germany. |
| `simulateMaintenanceEvent` | The method `compute.beta.InstancesService.SimulateMaintenanceEvent` is not available in Google Cloud Dedicated in Germany. |
| `start` | The method `compute.beta.InstancesService.Start` is not available in Google Cloud Dedicated in Germany. |
| `startWithEncryptionKey` | The method `compute.beta.InstancesService.StartWithEncryptionKey` is not available in Google Cloud Dedicated in Germany. |
| `stop` | The method `compute.beta.InstancesService.Stop` is not available in Google Cloud Dedicated in Germany. |
| `suspend` | The method `compute.beta.InstancesService.Suspend` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.InstancesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.InstancesService.Update` is not available in Google Cloud Dedicated in Germany. |
| `updateAccessConfig` | The method `compute.beta.InstancesService.UpdateAccessConfig` is not available in Google Cloud Dedicated in Germany. |
| `updateDisplayDevice` | The method `compute.beta.InstancesService.UpdateDisplayDevice` is not available in Google Cloud Dedicated in Germany. |
| `updateNetworkInterface` | The method `compute.beta.InstancesService.UpdateNetworkInterface` is not available in Google Cloud Dedicated in Germany. |
| `updateShieldedInstanceConfig` | The method `compute.beta.InstancesService.UpdateShieldedInstanceConfig` is not available in Google Cloud Dedicated in Germany. |
| `updateShieldedVmConfig` | The method `compute.beta.InstancesService.UpdateShieldedVmConfig` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.instantSnapshotGroups](/compute/docs/reference/rest/beta/instantSnapshotGroups)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.InstantSnapshotGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.InstantSnapshotGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.InstantSnapshotGroupsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.InstantSnapshotGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.InstantSnapshotGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.InstantSnapshotGroupsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.InstantSnapshotGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.instantSnapshots](/compute/docs/reference/rest/beta/instantSnapshots)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.InstantSnapshotsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.InstantSnapshotsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.InstantSnapshotsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.InstantSnapshotsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.InstantSnapshotsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.InstantSnapshotsService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.InstantSnapshotsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.InstantSnapshotsService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.InstantSnapshotsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.interconnectAttachmentGroups](/compute/docs/reference/rest/beta/interconnectAttachmentGroups)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.InterconnectAttachmentGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.InterconnectAttachmentGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.InterconnectAttachmentGroupsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `getOperationalStatus` | The method `compute.beta.InterconnectAttachmentGroupsService.GetOperationalStatus` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.InterconnectAttachmentGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.InterconnectAttachmentGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.InterconnectAttachmentGroupsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.InterconnectAttachmentGroupsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.InterconnectAttachmentGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.interconnectAttachments](/compute/docs/reference/rest/beta/interconnectAttachments)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.InterconnectAttachmentsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.InterconnectAttachmentsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.InterconnectAttachmentsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.InterconnectAttachmentsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.InterconnectAttachmentsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.InterconnectAttachmentsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.InterconnectAttachmentsService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.InterconnectAttachmentsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.interconnectGroups](/compute/docs/reference/rest/beta/interconnectGroups)

| Methods | |
| --- | --- |
| `createMembers` | The method `compute.beta.InterconnectGroupsService.CreateMembers` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.InterconnectGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.InterconnectGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.InterconnectGroupsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `getOperationalStatus` | The method `compute.beta.InterconnectGroupsService.GetOperationalStatus` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.InterconnectGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.InterconnectGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.InterconnectGroupsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.InterconnectGroupsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.InterconnectGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.interconnectLocations](/compute/docs/reference/rest/beta/interconnectLocations)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.InterconnectLocationsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.InterconnectLocationsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.interconnectRemoteLocations](/compute/docs/reference/rest/beta/interconnectRemoteLocations)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.InterconnectRemoteLocationsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.InterconnectRemoteLocationsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.interconnects](/compute/docs/reference/rest/beta/interconnects)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.InterconnectsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.InterconnectsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getDiagnostics` | The method `compute.beta.InterconnectsService.GetDiagnostics` is not available in Google Cloud Dedicated in Germany. |
| `getMacsecConfig` | The method `compute.beta.InterconnectsService.GetMacsecConfig` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.InterconnectsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.InterconnectsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.InterconnectsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.InterconnectsService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `setName` | The method `compute.beta.InterconnectsService.SetName` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.InterconnectsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.licenseCodes](/compute/docs/reference/rest/beta/licenseCodes)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.LicenseCodesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.LicenseCodesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.LicenseCodesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.LicenseCodesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.licenses](/compute/docs/reference/rest/beta/licenses)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.LicensesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.LicensesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.LicensesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.LicensesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.LicensesService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.LicensesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.LicensesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.LicensesService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.machineImages](/compute/docs/reference/rest/beta/machineImages)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.MachineImagesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.MachineImagesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.MachineImagesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.MachineImagesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.MachineImagesService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.MachineImagesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.MachineImagesService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.MachineImagesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.machineTypes](/compute/docs/reference/rest/beta/machineTypes)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.MachineTypesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.MachineTypesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.MachineTypesService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.managedRulesets](/compute/docs/reference/rest/beta/managedRulesets)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.ManagedRulesetsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.ManagedRulesetsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.networkAttachments](/compute/docs/reference/rest/beta/networkAttachments)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.NetworkAttachmentsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.NetworkAttachmentsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.NetworkAttachmentsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.NetworkAttachmentsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.NetworkAttachmentsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.NetworkAttachmentsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.NetworkAttachmentsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.NetworkAttachmentsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.NetworkAttachmentsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.networkEdgeSecurityServices](/compute/docs/reference/rest/beta/networkEdgeSecurityServices)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.NetworkEdgeSecurityServicesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.NetworkEdgeSecurityServicesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.NetworkEdgeSecurityServicesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.NetworkEdgeSecurityServicesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.NetworkEdgeSecurityServicesService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.networkEndpointGroups](/compute/docs/reference/rest/beta/networkEndpointGroups)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.NetworkEndpointGroupsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `attachNetworkEndpoints` | The method `compute.beta.NetworkEndpointGroupsService.AttachNetworkEndpoints` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.NetworkEndpointGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `detachNetworkEndpoints` | The method `compute.beta.NetworkEndpointGroupsService.DetachNetworkEndpoints` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.NetworkEndpointGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.NetworkEndpointGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.NetworkEndpointGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `listNetworkEndpoints` | The method `compute.beta.NetworkEndpointGroupsService.ListNetworkEndpoints` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.NetworkEndpointGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.networkFirewallPolicies](/compute/docs/reference/rest/beta/networkFirewallPolicies)

| Methods | |
| --- | --- |
| `addAssociation` | The method `compute.beta.NetworkFirewallPoliciesService.AddAssociation` is not available in Google Cloud Dedicated in Germany. |
| `addPacketMirroringRule` | The method `compute.beta.NetworkFirewallPoliciesService.AddPacketMirroringRule` is not available in Google Cloud Dedicated in Germany. |
| `addRule` | The method `compute.beta.NetworkFirewallPoliciesService.AddRule` is not available in Google Cloud Dedicated in Germany. |
| `aggregatedList` | The method `compute.beta.NetworkFirewallPoliciesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `cloneRules` | The method `compute.beta.NetworkFirewallPoliciesService.CloneRules` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.NetworkFirewallPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.NetworkFirewallPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getAssociation` | The method `compute.beta.NetworkFirewallPoliciesService.GetAssociation` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.NetworkFirewallPoliciesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `getPacketMirroringRule` | The method `compute.beta.NetworkFirewallPoliciesService.GetPacketMirroringRule` is not available in Google Cloud Dedicated in Germany. |
| `getRule` | The method `compute.beta.NetworkFirewallPoliciesService.GetRule` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.NetworkFirewallPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.NetworkFirewallPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.NetworkFirewallPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `patchPacketMirroringRule` | The method `compute.beta.NetworkFirewallPoliciesService.PatchPacketMirroringRule` is not available in Google Cloud Dedicated in Germany. |
| `patchRule` | The method `compute.beta.NetworkFirewallPoliciesService.PatchRule` is not available in Google Cloud Dedicated in Germany. |
| `removeAssociation` | The method `compute.beta.NetworkFirewallPoliciesService.RemoveAssociation` is not available in Google Cloud Dedicated in Germany. |
| `removePacketMirroringRule` | The method `compute.beta.NetworkFirewallPoliciesService.RemovePacketMirroringRule` is not available in Google Cloud Dedicated in Germany. |
| `removeRule` | The method `compute.beta.NetworkFirewallPoliciesService.RemoveRule` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.NetworkFirewallPoliciesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.NetworkFirewallPoliciesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.networkProfiles](/compute/docs/reference/rest/beta/networkProfiles)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.NetworkProfilesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.NetworkProfilesService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.networks](/compute/docs/reference/rest/beta/networks)

| Methods | |
| --- | --- |
| `addPeering` | The method `compute.beta.NetworksService.AddPeering` is not available in Google Cloud Dedicated in Germany. |
| `cancelRequestRemovePeering` | The method `compute.beta.NetworksService.CancelRequestRemovePeering` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.NetworksService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.NetworksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getEffectiveFirewalls` | The method `compute.beta.NetworksService.GetEffectiveFirewalls` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.NetworksService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.NetworksService.List` is not available in Google Cloud Dedicated in Germany. |
| `listPeeringRoutes` | The method `compute.beta.NetworksService.ListPeeringRoutes` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.NetworksService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `removePeering` | The method `compute.beta.NetworksService.RemovePeering` is not available in Google Cloud Dedicated in Germany. |
| `requestRemovePeering` | The method `compute.beta.NetworksService.RequestRemovePeering` is not available in Google Cloud Dedicated in Germany. |
| `switchToCustomMode` | The method `compute.beta.NetworksService.SwitchToCustomMode` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.NetworksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `updatePeering` | The method `compute.beta.NetworksService.UpdatePeering` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.nodeGroups](/compute/docs/reference/rest/beta/nodeGroups)

| Methods | |
| --- | --- |
| `addNodes` | The method `compute.beta.NodeGroupsService.AddNodes` is not available in Google Cloud Dedicated in Germany. |
| `aggregatedList` | The method `compute.beta.NodeGroupsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.NodeGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `deleteNodes` | The method `compute.beta.NodeGroupsService.DeleteNodes` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.NodeGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.NodeGroupsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.NodeGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.NodeGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `listNodes` | The method `compute.beta.NodeGroupsService.ListNodes` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.NodeGroupsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `performMaintenance` | The method `compute.beta.NodeGroupsService.PerformMaintenance` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.NodeGroupsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setNodeTemplate` | The method `compute.beta.NodeGroupsService.SetNodeTemplate` is not available in Google Cloud Dedicated in Germany. |
| `simulateMaintenanceEvent` | The method `compute.beta.NodeGroupsService.SimulateMaintenanceEvent` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.NodeGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.nodeTemplates](/compute/docs/reference/rest/beta/nodeTemplates)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.NodeTemplatesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.NodeTemplatesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.NodeTemplatesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.NodeTemplatesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.NodeTemplatesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.NodeTemplatesService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.NodeTemplatesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.NodeTemplatesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.nodeTypes](/compute/docs/reference/rest/beta/nodeTypes)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.NodeTypesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.NodeTypesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.NodeTypesService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.organizationRolloutPlans](/compute/docs/reference/rest/beta/organizationRolloutPlans)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.OrganizationRolloutPlansService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.OrganizationRolloutPlansService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.OrganizationRolloutPlansService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.OrganizationRolloutPlansService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.organizationRollouts](/compute/docs/reference/rest/beta/organizationRollouts)

| Methods | |
| --- | --- |
| `advance` | The method `compute.beta.OrganizationRolloutsService.Advance` is not available in Google Cloud Dedicated in Germany. |
| `cancel` | The method `compute.beta.OrganizationRolloutsService.Cancel` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.OrganizationRolloutsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.OrganizationRolloutsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.OrganizationRolloutsService.List` is not available in Google Cloud Dedicated in Germany. |
| `pause` | The method `compute.beta.OrganizationRolloutsService.Pause` is not available in Google Cloud Dedicated in Germany. |
| `resume` | The method `compute.beta.OrganizationRolloutsService.Resume` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.organizationSecurityPolicies](/compute/docs/reference/rest/beta/organizationSecurityPolicies)

| Methods | |
| --- | --- |
| `addAssociation` | The method `compute.beta.OrganizationSecurityPoliciesService.AddAssociation` is not available in Google Cloud Dedicated in Germany. |
| `addRule` | The method `compute.beta.OrganizationSecurityPoliciesService.AddRule` is not available in Google Cloud Dedicated in Germany. |
| `copyRules` | The method `compute.beta.OrganizationSecurityPoliciesService.CopyRules` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.OrganizationSecurityPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.OrganizationSecurityPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getAssociation` | The method `compute.beta.OrganizationSecurityPoliciesService.GetAssociation` is not available in Google Cloud Dedicated in Germany. |
| `getRule` | The method `compute.beta.OrganizationSecurityPoliciesService.GetRule` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.OrganizationSecurityPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.OrganizationSecurityPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `listAssociations` | The method `compute.beta.OrganizationSecurityPoliciesService.ListAssociations` is not available in Google Cloud Dedicated in Germany. |
| `listPreconfiguredExpressionSets` | The method `compute.beta.OrganizationSecurityPoliciesService.ListPreconfiguredExpressionSets` is not available in Google Cloud Dedicated in Germany. |
| `move` | The method `compute.beta.OrganizationSecurityPoliciesService.Move` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.OrganizationSecurityPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `patchRule` | The method `compute.beta.OrganizationSecurityPoliciesService.PatchRule` is not available in Google Cloud Dedicated in Germany. |
| `removeAssociation` | The method `compute.beta.OrganizationSecurityPoliciesService.RemoveAssociation` is not available in Google Cloud Dedicated in Germany. |
| `removeRule` | The method `compute.beta.OrganizationSecurityPoliciesService.RemoveRule` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.organizationSnapshotRecycleBinPolicy](/compute/docs/reference/rest/beta/organizationSnapshotRecycleBinPolicy)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.OrganizationSnapshotRecycleBinPolicyService.Get` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.OrganizationSnapshotRecycleBinPolicyService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.packetMirrorings](/compute/docs/reference/rest/beta/packetMirrorings)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.PacketMirroringsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.PacketMirroringsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.PacketMirroringsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.PacketMirroringsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.PacketMirroringsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.PacketMirroringsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.PacketMirroringsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.previewFeatures](/compute/docs/reference/rest/beta/previewFeatures)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.PreviewFeaturesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.PreviewFeaturesService.List` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.PreviewFeaturesService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.projectViews](/compute/docs/reference/rest/beta/projectViews)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.ProjectViewsService.Get` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.projects](/compute/docs/reference/rest/beta/projects)

| Methods | |
| --- | --- |
| `disableXpnHost` | The method `compute.beta.ProjectsService.DisableXpnHost` is not available in Google Cloud Dedicated in Germany. |
| `disableXpnResource` | The method `compute.beta.ProjectsService.DisableXpnResource` is not available in Google Cloud Dedicated in Germany. |
| `enableXpnHost` | The method `compute.beta.ProjectsService.EnableXpnHost` is not available in Google Cloud Dedicated in Germany. |
| `enableXpnResource` | The method `compute.beta.ProjectsService.EnableXpnResource` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.ProjectsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getXpnHost` | The method `compute.beta.ProjectsService.GetXpnHost` is not available in Google Cloud Dedicated in Germany. |
| `getXpnResources` | The method `compute.beta.ProjectsService.GetXpnResources` is not available in Google Cloud Dedicated in Germany. |
| `listXpnHosts` | The method `compute.beta.ProjectsService.ListXpnHosts` is not available in Google Cloud Dedicated in Germany. |
| `moveDisk **(deprecated)**` | The method `compute.beta.ProjectsService.MoveDisk` is not available in Google Cloud Dedicated in Germany. |
| `moveInstance **(deprecated)**` | The method `compute.beta.ProjectsService.MoveInstance` is not available in Google Cloud Dedicated in Germany. |
| `setCloudArmorTier` | The method `compute.beta.ProjectsService.SetCloudArmorTier` is not available in Google Cloud Dedicated in Germany. |
| `setCommonInstanceMetadata` | The method `compute.beta.ProjectsService.SetCommonInstanceMetadata` is not available in Google Cloud Dedicated in Germany. |
| `setDefaultNetworkTier` | The method `compute.beta.ProjectsService.SetDefaultNetworkTier` is not available in Google Cloud Dedicated in Germany. |
| `setManagedProtectionTier` | The method `compute.beta.ProjectsService.SetManagedProtectionTier` is not available in Google Cloud Dedicated in Germany. |
| `setUsageExportBucket` | The method `compute.beta.ProjectsService.SetUsageExportBucket` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.publicAdvertisedPrefixes](/compute/docs/reference/rest/beta/publicAdvertisedPrefixes)

| Methods | |
| --- | --- |
| `announce` | The method `compute.beta.PublicAdvertisedPrefixesService.Announce` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.PublicAdvertisedPrefixesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.PublicAdvertisedPrefixesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.PublicAdvertisedPrefixesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.PublicAdvertisedPrefixesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.PublicAdvertisedPrefixesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `withdraw` | The method `compute.beta.PublicAdvertisedPrefixesService.Withdraw` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.publicDelegatedPrefixes](/compute/docs/reference/rest/beta/publicDelegatedPrefixes)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.PublicDelegatedPrefixesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `announce` | The method `compute.beta.PublicDelegatedPrefixesService.Announce` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.PublicDelegatedPrefixesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.PublicDelegatedPrefixesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.PublicDelegatedPrefixesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.PublicDelegatedPrefixesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.PublicDelegatedPrefixesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `withdraw` | The method `compute.beta.PublicDelegatedPrefixesService.Withdraw` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.recoverableSnapshots](/compute/docs/reference/rest/beta/recoverableSnapshots)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RecoverableSnapshotsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RecoverableSnapshotsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.RecoverableSnapshotsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RecoverableSnapshotsService.List` is not available in Google Cloud Dedicated in Germany. |
| `recover` | The method `compute.beta.RecoverableSnapshotsService.Recover` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.RecoverableSnapshotsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RecoverableSnapshotsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionAutoscalers](/compute/docs/reference/rest/beta/regionAutoscalers)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionAutoscalersService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionAutoscalersService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionAutoscalersService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionAutoscalersService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionAutoscalersService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionAutoscalersService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.RegionAutoscalersService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionBackendBuckets](/compute/docs/reference/rest/beta/regionBackendBuckets)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionBackendBucketsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionBackendBucketsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.RegionBackendBucketsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionBackendBucketsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionBackendBucketsService.List` is not available in Google Cloud Dedicated in Germany. |
| `listUsable` | The method `compute.beta.RegionBackendBucketsService.ListUsable` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionBackendBucketsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.RegionBackendBucketsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionBackendBucketsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionBackendServices](/compute/docs/reference/rest/beta/regionBackendServices)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionBackendServicesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionBackendServicesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getHealth` | The method `compute.beta.RegionBackendServicesService.GetHealth` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.RegionBackendServicesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionBackendServicesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionBackendServicesService.List` is not available in Google Cloud Dedicated in Germany. |
| `listUsable` | The method `compute.beta.RegionBackendServicesService.ListUsable` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionBackendServicesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.RegionBackendServicesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setSecurityPolicy` | The method `compute.beta.RegionBackendServicesService.SetSecurityPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionBackendServicesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.RegionBackendServicesService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionCommitments](/compute/docs/reference/rest/beta/regionCommitments)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.RegionCommitmentsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionCommitmentsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionCommitmentsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionCommitmentsService.List` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionCommitmentsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.RegionCommitmentsService.Update` is not available in Google Cloud Dedicated in Germany. |
| `updateReservations` | The method `compute.beta.RegionCommitmentsService.UpdateAllocations` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionCompositeHealthChecks](/compute/docs/reference/rest/beta/regionCompositeHealthChecks)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.RegionCompositeHealthChecksService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RegionCompositeHealthChecksService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionCompositeHealthChecksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getHealth` | The method `compute.beta.RegionCompositeHealthChecksService.GetHealth` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionCompositeHealthChecksService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionCompositeHealthChecksService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionCompositeHealthChecksService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionCompositeHealthChecksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionDiskSettings](/compute/docs/reference/rest/beta/regionDiskSettings)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.RegionDiskSettingsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionDiskSettingsService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionDiskTypes](/compute/docs/reference/rest/beta/regionDiskTypes)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.RegionDiskTypesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionDiskTypesService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionDisks](/compute/docs/reference/rest/beta/regionDisks)

| Methods | |
| --- | --- |
| `addResourcePolicies` | The method `compute.beta.RegionDisksService.AddResourcePolicies` is not available in Google Cloud Dedicated in Germany. |
| `bulkInsert` | The method `compute.beta.RegionDisksService.BulkInsert` is not available in Google Cloud Dedicated in Germany. |
| `createSnapshot` | The method `compute.beta.RegionDisksService.CreateSnapshot` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RegionDisksService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionDisksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.RegionDisksService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionDisksService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionDisksService.List` is not available in Google Cloud Dedicated in Germany. |
| `removeResourcePolicies` | The method `compute.beta.RegionDisksService.RemoveResourcePolicies` is not available in Google Cloud Dedicated in Germany. |
| `resize` | The method `compute.beta.RegionDisksService.Resize` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.RegionDisksService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.RegionDisksService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `startAsyncReplication` | The method `compute.beta.RegionDisksService.StartAsyncReplication` is not available in Google Cloud Dedicated in Germany. |
| `stopAsyncReplication` | The method `compute.beta.RegionDisksService.StopAsyncReplication` is not available in Google Cloud Dedicated in Germany. |
| `stopGroupAsyncReplication` | The method `compute.beta.RegionDisksService.StopGroupAsyncReplication` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionDisksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.RegionDisksService.Update` is not available in Google Cloud Dedicated in Germany. |
| `updateKmsKey` | The method `compute.beta.RegionDisksService.UpdateKmsKey` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionHealthAggregationPolicies](/compute/docs/reference/rest/beta/regionHealthAggregationPolicies)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.RegionHealthAggregationPoliciesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RegionHealthAggregationPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionHealthAggregationPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionHealthAggregationPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionHealthAggregationPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionHealthAggregationPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionHealthAggregationPoliciesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionHealthCheckServices](/compute/docs/reference/rest/beta/regionHealthCheckServices)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.RegionHealthCheckServicesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RegionHealthCheckServicesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionHealthCheckServicesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionHealthCheckServicesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionHealthCheckServicesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionHealthCheckServicesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionHealthCheckServicesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionHealthChecks](/compute/docs/reference/rest/beta/regionHealthChecks)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionHealthChecksService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionHealthChecksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionHealthChecksService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionHealthChecksService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionHealthChecksService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionHealthChecksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.RegionHealthChecksService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionHealthSources](/compute/docs/reference/rest/beta/regionHealthSources)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.RegionHealthSourcesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RegionHealthSourcesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionHealthSourcesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getHealth` | The method `compute.beta.RegionHealthSourcesService.GetHealth` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionHealthSourcesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionHealthSourcesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionHealthSourcesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionHealthSourcesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionInstanceGroupManagerResizeRequests](/compute/docs/reference/rest/beta/regionInstanceGroupManagerResizeRequests)

| Methods | |
| --- | --- |
| `cancel` | The method `compute.beta.RegionInstanceGroupManagerResizeRequestsService.Cancel` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RegionInstanceGroupManagerResizeRequestsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionInstanceGroupManagerResizeRequestsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionInstanceGroupManagerResizeRequestsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionInstanceGroupManagerResizeRequestsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionInstanceGroupManagers](/compute/docs/reference/rest/beta/regionInstanceGroupManagers)

| Methods | |
| --- | --- |
| `abandonInstances` | The method `compute.beta.RegionInstanceGroupManagersService.AbandonInstances` is not available in Google Cloud Dedicated in Germany. |
| `adoptInstances` | The method `compute.beta.RegionInstanceGroupManagersService.AdoptInstances` is not available in Google Cloud Dedicated in Germany. |
| `applyUpdatesToInstances` | The method `compute.beta.RegionInstanceGroupManagersService.ApplyUpdatesToInstances` is not available in Google Cloud Dedicated in Germany. |
| `createInstances` | The method `compute.beta.RegionInstanceGroupManagersService.CreateInstances` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RegionInstanceGroupManagersService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `deleteInstances` | The method `compute.beta.RegionInstanceGroupManagersService.DeleteInstances` is not available in Google Cloud Dedicated in Germany. |
| `deletePerInstanceConfigs` | The method `compute.beta.RegionInstanceGroupManagersService.DeletePerInstanceConfigs` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionInstanceGroupManagersService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionInstanceGroupManagersService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionInstanceGroupManagersService.List` is not available in Google Cloud Dedicated in Germany. |
| `listErrors` | The method `compute.beta.RegionInstanceGroupManagersService.ListErrors` is not available in Google Cloud Dedicated in Germany. |
| `listManagedInstances` | The method `compute.beta.RegionInstanceGroupManagersService.ListManagedInstances` is not available in Google Cloud Dedicated in Germany. |
| `listPerInstanceConfigs` | The method `compute.beta.RegionInstanceGroupManagersService.ListPerInstanceConfigs` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionInstanceGroupManagersService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `patchPerInstanceConfigs` | The method `compute.beta.RegionInstanceGroupManagersService.PatchPerInstanceConfigs` is not available in Google Cloud Dedicated in Germany. |
| `recreateInstances` | The method `compute.beta.RegionInstanceGroupManagersService.RecreateInstances` is not available in Google Cloud Dedicated in Germany. |
| `resize` | The method `compute.beta.RegionInstanceGroupManagersService.Resize` is not available in Google Cloud Dedicated in Germany. |
| `resizeAdvanced` | The method `compute.beta.RegionInstanceGroupManagersService.ResizeAdvanced` is not available in Google Cloud Dedicated in Germany. |
| `resumeInstances` | The method `compute.beta.RegionInstanceGroupManagersService.ResumeInstances` is not available in Google Cloud Dedicated in Germany. |
| `setAutoHealingPolicies **(deprecated)**` | The method `compute.beta.RegionInstanceGroupManagersService.SetAutoHealingPolicies` is not available in Google Cloud Dedicated in Germany. |
| `setInstanceTemplate` | The method `compute.beta.RegionInstanceGroupManagersService.SetInstanceTemplate` is not available in Google Cloud Dedicated in Germany. |
| `setTargetPools` | The method `compute.beta.RegionInstanceGroupManagersService.SetTargetPools` is not available in Google Cloud Dedicated in Germany. |
| `startInstances` | The method `compute.beta.RegionInstanceGroupManagersService.StartInstances` is not available in Google Cloud Dedicated in Germany. |
| `stopInstances` | The method `compute.beta.RegionInstanceGroupManagersService.StopInstances` is not available in Google Cloud Dedicated in Germany. |
| `suspendInstances` | The method `compute.beta.RegionInstanceGroupManagersService.SuspendInstances` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionInstanceGroupManagersService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.RegionInstanceGroupManagersService.Update` is not available in Google Cloud Dedicated in Germany. |
| `updatePerInstanceConfigs` | The method `compute.beta.RegionInstanceGroupManagersService.UpdatePerInstanceConfigs` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionInstanceGroups](/compute/docs/reference/rest/beta/regionInstanceGroups)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.RegionInstanceGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionInstanceGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `listInstances` | The method `compute.beta.RegionInstanceGroupsService.ListInstances` is not available in Google Cloud Dedicated in Germany. |
| `setNamedPorts` | The method `compute.beta.RegionInstanceGroupsService.SetNamedPorts` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionInstanceGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionInstanceTemplates](/compute/docs/reference/rest/beta/regionInstanceTemplates)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionInstanceTemplatesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionInstanceTemplatesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionInstanceTemplatesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionInstanceTemplatesService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionInstances](/compute/docs/reference/rest/beta/regionInstances)

| Methods | |
| --- | --- |
| `bulkInsert` | The method `compute.beta.RegionInstancesService.BulkInsert` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionInstantSnapshotGroups](/compute/docs/reference/rest/beta/regionInstantSnapshotGroups)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionInstantSnapshotGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionInstantSnapshotGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.RegionInstantSnapshotGroupsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionInstantSnapshotGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionInstantSnapshotGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.RegionInstantSnapshotGroupsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionInstantSnapshotGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionInstantSnapshots](/compute/docs/reference/rest/beta/regionInstantSnapshots)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionInstantSnapshotsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionInstantSnapshotsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.RegionInstantSnapshotsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionInstantSnapshotsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionInstantSnapshotsService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.RegionInstantSnapshotsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.RegionInstantSnapshotsService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionInstantSnapshotsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionMultiMigMembers](/compute/docs/reference/rest/beta/regionMultiMigMembers)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.RegionMultiMigMembersService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionMultiMigMembersService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionMultiMigs](/compute/docs/reference/rest/beta/regionMultiMigs)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionMultiMigsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionMultiMigsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionMultiMigsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionMultiMigsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionNetworkEndpointGroups](/compute/docs/reference/rest/beta/regionNetworkEndpointGroups)

| Methods | |
| --- | --- |
| `attachNetworkEndpoints` | The method `compute.beta.RegionNetworkEndpointGroupsService.AttachNetworkEndpoints` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RegionNetworkEndpointGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `detachNetworkEndpoints` | The method `compute.beta.RegionNetworkEndpointGroupsService.DetachNetworkEndpoints` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionNetworkEndpointGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionNetworkEndpointGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionNetworkEndpointGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `listNetworkEndpoints` | The method `compute.beta.RegionNetworkEndpointGroupsService.ListNetworkEndpoints` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionNetworkFirewallPolicies](/compute/docs/reference/rest/beta/regionNetworkFirewallPolicies)

| Methods | |
| --- | --- |
| `addAssociation` | The method `compute.beta.RegionNetworkFirewallPoliciesService.AddAssociation` is not available in Google Cloud Dedicated in Germany. |
| `addRule` | The method `compute.beta.RegionNetworkFirewallPoliciesService.AddRule` is not available in Google Cloud Dedicated in Germany. |
| `cloneRules` | The method `compute.beta.RegionNetworkFirewallPoliciesService.CloneRules` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RegionNetworkFirewallPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionNetworkFirewallPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getAssociation` | The method `compute.beta.RegionNetworkFirewallPoliciesService.GetAssociation` is not available in Google Cloud Dedicated in Germany. |
| `getEffectiveFirewalls` | The method `compute.beta.RegionNetworkFirewallPoliciesService.GetEffectiveFirewalls` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.RegionNetworkFirewallPoliciesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `getRule` | The method `compute.beta.RegionNetworkFirewallPoliciesService.GetRule` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionNetworkFirewallPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionNetworkFirewallPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionNetworkFirewallPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `patchAssociation` | The method `compute.beta.RegionNetworkFirewallPoliciesService.PatchAssociation` is not available in Google Cloud Dedicated in Germany. |
| `patchRule` | The method `compute.beta.RegionNetworkFirewallPoliciesService.PatchRule` is not available in Google Cloud Dedicated in Germany. |
| `removeAssociation` | The method `compute.beta.RegionNetworkFirewallPoliciesService.RemoveAssociation` is not available in Google Cloud Dedicated in Germany. |
| `removeRule` | The method `compute.beta.RegionNetworkFirewallPoliciesService.RemoveRule` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.RegionNetworkFirewallPoliciesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionNetworkFirewallPoliciesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionNetworkPolicies](/compute/docs/reference/rest/beta/regionNetworkPolicies)

| Methods | |
| --- | --- |
| `addAssociation` | The method `compute.beta.RegionNetworkPoliciesService.AddAssociation` is not available in Google Cloud Dedicated in Germany. |
| `addTrafficClassificationRule` | The method `compute.beta.RegionNetworkPoliciesService.AddTrafficClassificationRule` is not available in Google Cloud Dedicated in Germany. |
| `aggregatedList` | The method `compute.beta.RegionNetworkPoliciesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RegionNetworkPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionNetworkPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getAssociation` | The method `compute.beta.RegionNetworkPoliciesService.GetAssociation` is not available in Google Cloud Dedicated in Germany. |
| `getTrafficClassificationRule` | The method `compute.beta.RegionNetworkPoliciesService.GetTrafficClassificationRule` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionNetworkPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionNetworkPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionNetworkPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `patchTrafficClassificationRule` | The method `compute.beta.RegionNetworkPoliciesService.PatchTrafficClassificationRule` is not available in Google Cloud Dedicated in Germany. |
| `removeAssociation` | The method `compute.beta.RegionNetworkPoliciesService.RemoveAssociation` is not available in Google Cloud Dedicated in Germany. |
| `removeTrafficClassificationRule` | The method `compute.beta.RegionNetworkPoliciesService.RemoveTrafficClassificationRule` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionNotificationEndpoints](/compute/docs/reference/rest/beta/regionNotificationEndpoints)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.RegionNotificationEndpointsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RegionNotificationEndpointsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionNotificationEndpointsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionNotificationEndpointsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionNotificationEndpointsService.List` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionNotificationEndpointsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionOperations](/compute/docs/reference/rest/beta/regionOperations)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionOperationsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionOperationsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionOperationsService.List` is not available in Google Cloud Dedicated in Germany. |
| `wait` | The method `compute.beta.RegionOperationsService.Wait` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionSecurityPolicies](/compute/docs/reference/rest/beta/regionSecurityPolicies)

| Methods | |
| --- | --- |
| `addRule` | The method `compute.beta.RegionSecurityPoliciesService.AddRule` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RegionSecurityPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionSecurityPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getRule` | The method `compute.beta.RegionSecurityPoliciesService.GetRule` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionSecurityPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionSecurityPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionSecurityPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `patchRule` | The method `compute.beta.RegionSecurityPoliciesService.PatchRule` is not available in Google Cloud Dedicated in Germany. |
| `removeRule` | The method `compute.beta.RegionSecurityPoliciesService.RemoveRule` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.RegionSecurityPoliciesService.SetLabels` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionSnapshotSettings](/compute/docs/reference/rest/beta/regionSnapshotSettings)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.RegionSnapshotSettingsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionSnapshotSettingsService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionSnapshots](/compute/docs/reference/rest/beta/regionSnapshots)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionSnapshotsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionSnapshotsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.RegionSnapshotsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionSnapshotsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionSnapshotsService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.RegionSnapshotsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.RegionSnapshotsService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionSnapshotsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `updateKmsKey` | The method `compute.beta.RegionSnapshotsService.UpdateKmsKey` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionSslCertificates](/compute/docs/reference/rest/beta/regionSslCertificates)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionSslCertificatesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionSslCertificatesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionSslCertificatesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionSslCertificatesService.List` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionSslCertificatesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionSslPolicies](/compute/docs/reference/rest/beta/regionSslPolicies)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionSslPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionSslPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.RegionSslPoliciesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionSslPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionSslPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `listAvailableFeatures` | The method `compute.beta.RegionSslPoliciesService.ListAvailableFeatures` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionSslPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.RegionSslPoliciesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionSslPoliciesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionTargetHttpProxies](/compute/docs/reference/rest/beta/regionTargetHttpProxies)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionTargetHttpProxiesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionTargetHttpProxiesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionTargetHttpProxiesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionTargetHttpProxiesService.List` is not available in Google Cloud Dedicated in Germany. |
| `setUrlMap` | The method `compute.beta.RegionTargetHttpProxiesService.SetUrlMap` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionTargetHttpProxiesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionTargetHttpsProxies](/compute/docs/reference/rest/beta/regionTargetHttpsProxies)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionTargetHttpsProxiesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionTargetHttpsProxiesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionTargetHttpsProxiesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionTargetHttpsProxiesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionTargetHttpsProxiesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setSslCertificates` | The method `compute.beta.RegionTargetHttpsProxiesService.SetSslCertificates` is not available in Google Cloud Dedicated in Germany. |
| `setUrlMap` | The method `compute.beta.RegionTargetHttpsProxiesService.SetUrlMap` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionTargetHttpsProxiesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionTargetTcpProxies](/compute/docs/reference/rest/beta/regionTargetTcpProxies)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionTargetTcpProxiesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionTargetTcpProxiesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionTargetTcpProxiesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionTargetTcpProxiesService.List` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionTargetTcpProxiesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionUrlMaps](/compute/docs/reference/rest/beta/regionUrlMaps)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RegionUrlMapsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionUrlMapsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionUrlMapsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `invalidateCache` | The method `compute.beta.RegionUrlMapsService.InvalidateCache` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionUrlMapsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionUrlMapsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionUrlMapsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.RegionUrlMapsService.Update` is not available in Google Cloud Dedicated in Germany. |
| `validate` | The method `compute.beta.RegionUrlMapsService.Validate` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regionZones](/compute/docs/reference/rest/beta/regionZones)

| Methods | |
| --- | --- |
| `list` | The method `compute.beta.RegionZonesService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.regions](/compute/docs/reference/rest/beta/regions)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.RegionsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionsService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.reliabilityRisks](/compute/docs/reference/rest/beta/reliabilityRisks)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.ReliabilityRisksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.ReliabilityRisksService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.reservationBlocks](/compute/docs/reference/rest/beta/reservationBlocks)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.ReservationBlocksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.ReservationBlocksService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.ReservationBlocksService.List` is not available in Google Cloud Dedicated in Germany. |
| `performMaintenance` | The method `compute.beta.ReservationBlocksService.PerformMaintenance` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.ReservationBlocksService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.ReservationBlocksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.reservationSlots](/compute/docs/reference/rest/beta/reservationSlots)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.ReservationSlotsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getHealth` | The method `compute.beta.ReservationSlotsService.GetHealth` is not available in Google Cloud Dedicated in Germany. |
| `getVersion` | The method `compute.beta.ReservationSlotsService.GetVersion` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.ReservationSlotsService.List` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.ReservationSlotsService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.reservationSubBlocks](/compute/docs/reference/rest/beta/reservationSubBlocks)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.ReservationSubBlocksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.ReservationSubBlocksService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `getVersion` | The method `compute.beta.ReservationSubBlocksService.GetVersion` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.ReservationSubBlocksService.List` is not available in Google Cloud Dedicated in Germany. |
| `performMaintenance` | The method `compute.beta.ReservationSubBlocksService.PerformMaintenance` is not available in Google Cloud Dedicated in Germany. |
| `reportFaulty` | The method `compute.beta.ReservationSubBlocksService.ReportFaulty` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.ReservationSubBlocksService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.ReservationSubBlocksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.reservations](/compute/docs/reference/rest/beta/reservations)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.AllocationsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.AllocationsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.AllocationsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.AllocationsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.AllocationsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.AllocationsService.List` is not available in Google Cloud Dedicated in Germany. |
| `performMaintenance` | The method `compute.beta.AllocationsService.PerformMaintenance` is not available in Google Cloud Dedicated in Germany. |
| `resize` | The method `compute.beta.AllocationsService.Resize` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.AllocationsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.AllocationsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.AllocationsService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.resourcePolicies](/compute/docs/reference/rest/beta/resourcePolicies)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.ResourcePoliciesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.ResourcePoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.ResourcePoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.ResourcePoliciesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.ResourcePoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.ResourcePoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.ResourcePoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.ResourcePoliciesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.ResourcePoliciesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.rolloutPlans](/compute/docs/reference/rest/beta/rolloutPlans)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RolloutPlansService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RolloutPlansService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RolloutPlansService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RolloutPlansService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.rollouts](/compute/docs/reference/rest/beta/rollouts)

| Methods | |
| --- | --- |
| `advance` | The method `compute.beta.RolloutsService.Advance` is not available in Google Cloud Dedicated in Germany. |
| `cancel` | The method `compute.beta.RolloutsService.Cancel` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RolloutsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RolloutsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RolloutsService.List` is not available in Google Cloud Dedicated in Germany. |
| `pause` | The method `compute.beta.RolloutsService.Pause` is not available in Google Cloud Dedicated in Germany. |
| `resume` | The method `compute.beta.RolloutsService.Resume` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.routers](/compute/docs/reference/rest/beta/routers)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.RegionRoutersService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.RegionRoutersService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `deleteNamedSet` | The method `compute.beta.RegionRoutersService.DeleteNamedSet` is not available in Google Cloud Dedicated in Germany. |
| `deleteRoutePolicy` | The method `compute.beta.RegionRoutersService.DeleteRoutePolicy` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RegionRoutersService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getNamedSet` | The method `compute.beta.RegionRoutersService.GetNamedSet` is not available in Google Cloud Dedicated in Germany. |
| `getNatIpInfo` | The method `compute.beta.RegionRoutersService.GetNatIpInfo` is not available in Google Cloud Dedicated in Germany. |
| `getNatMappingInfo` | The method `compute.beta.RegionRoutersService.GetNatMappingInfo` is not available in Google Cloud Dedicated in Germany. |
| `getRoutePolicy` | The method `compute.beta.RegionRoutersService.GetRoutePolicy` is not available in Google Cloud Dedicated in Germany. |
| `getRouterStatus` | The method `compute.beta.RegionRoutersService.GetRouterStatus` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RegionRoutersService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RegionRoutersService.List` is not available in Google Cloud Dedicated in Germany. |
| `listBgpRoutes` | The method `compute.beta.RegionRoutersService.ListBgpRoutes` is not available in Google Cloud Dedicated in Germany. |
| `listNamedSets` | The method `compute.beta.RegionRoutersService.ListNamedSets` is not available in Google Cloud Dedicated in Germany. |
| `listRoutePolicies` | The method `compute.beta.RegionRoutersService.ListRoutePolicies` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.RegionRoutersService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `patchNamedSet` | The method `compute.beta.RegionRoutersService.PatchNamedSet` is not available in Google Cloud Dedicated in Germany. |
| `patchRoutePolicy` | The method `compute.beta.RegionRoutersService.PatchRoutePolicy` is not available in Google Cloud Dedicated in Germany. |
| `preview` | The method `compute.beta.RegionRoutersService.Preview` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RegionRoutersService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.RegionRoutersService.Update` is not available in Google Cloud Dedicated in Germany. |
| `updateNamedSet` | The method `compute.beta.RegionRoutersService.UpdateNamedSet` is not available in Google Cloud Dedicated in Germany. |
| `updateRoutePolicy` | The method `compute.beta.RegionRoutersService.UpdateRoutePolicy` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.routes](/compute/docs/reference/rest/beta/routes)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.RoutesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.RoutesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.RoutesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.RoutesService.List` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.RoutesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.securityPolicies](/compute/docs/reference/rest/beta/securityPolicies)

| Methods | |
| --- | --- |
| `addRule` | The method `compute.beta.SecurityPoliciesService.AddRule` is not available in Google Cloud Dedicated in Germany. |
| `aggregatedList` | The method `compute.beta.SecurityPoliciesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.SecurityPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.SecurityPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getRule` | The method `compute.beta.SecurityPoliciesService.GetRule` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.SecurityPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.SecurityPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `listPreconfiguredExpressionSets` | The method `compute.beta.SecurityPoliciesService.ListPreconfiguredExpressionSets` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.SecurityPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `patchRule` | The method `compute.beta.SecurityPoliciesService.PatchRule` is not available in Google Cloud Dedicated in Germany. |
| `removeRule` | The method `compute.beta.SecurityPoliciesService.RemoveRule` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.SecurityPoliciesService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.SecurityPoliciesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.serviceAttachments](/compute/docs/reference/rest/beta/serviceAttachments)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.ServiceAttachmentsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.ServiceAttachmentsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.ServiceAttachmentsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.ServiceAttachmentsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.ServiceAttachmentsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.ServiceAttachmentsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.ServiceAttachmentsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.ServiceAttachmentsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.ServiceAttachmentsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.snapshotGroups](/compute/docs/reference/rest/beta/snapshotGroups)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.SnapshotGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.SnapshotGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.SnapshotGroupsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.SnapshotGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.SnapshotGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.SnapshotGroupsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.SnapshotGroupsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.snapshotRecycleBinPolicy](/compute/docs/reference/rest/beta/snapshotRecycleBinPolicy)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.SnapshotRecycleBinPolicyService.Get` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.SnapshotRecycleBinPolicyService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.snapshotSettings](/compute/docs/reference/rest/beta/snapshotSettings)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.SnapshotSettingsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.SnapshotSettingsService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.snapshots](/compute/docs/reference/rest/beta/snapshots)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.SnapshotsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.SnapshotsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.SnapshotsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getEffectiveRecycleBinRule` | The method `compute.beta.SnapshotsService.GetEffectiveRecycleBinRule` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.SnapshotsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.SnapshotsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.SnapshotsService.List` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.SnapshotsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.SnapshotsService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.SnapshotsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `updateKmsKey` | The method `compute.beta.SnapshotsService.UpdateKmsKey` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.sslCertificates](/compute/docs/reference/rest/beta/sslCertificates)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.SslCertificatesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.SslCertificatesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.SslCertificatesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.SslCertificatesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.SslCertificatesService.List` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.SslCertificatesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.sslPolicies](/compute/docs/reference/rest/beta/sslPolicies)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.SslPoliciesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.SslPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.SslPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.SslPoliciesService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.SslPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.SslPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `listAvailableFeatures` | The method `compute.beta.SslPoliciesService.ListAvailableFeatures` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.SslPoliciesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.SslPoliciesService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.SslPoliciesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.storagePoolTypes](/compute/docs/reference/rest/beta/storagePoolTypes)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.StoragePoolTypesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.StoragePoolTypesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.StoragePoolTypesService.List` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.storagePools](/compute/docs/reference/rest/beta/storagePools)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.StoragePoolsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.StoragePoolsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.StoragePoolsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.StoragePoolsService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.StoragePoolsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.StoragePoolsService.List` is not available in Google Cloud Dedicated in Germany. |
| `listDisks` | The method `compute.beta.StoragePoolsService.ListDisks` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.StoragePoolsService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.StoragePoolsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.StoragePoolsService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.subnetworks](/compute/docs/reference/rest/beta/subnetworks)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.SubnetworksService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.SubnetworksService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `expandIpCidrRange` | The method `compute.beta.SubnetworksService.ExpandIpCidrRange` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.SubnetworksService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `compute.beta.SubnetworksService.GetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.SubnetworksService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.SubnetworksService.List` is not available in Google Cloud Dedicated in Germany. |
| `listUsable` | The method `compute.beta.SubnetworksService.ListUsable` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.SubnetworksService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `compute.beta.SubnetworksService.SetPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setPrivateIpGoogleAccess` | The method `compute.beta.SubnetworksService.SetPrivateIpGoogleAccess` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.SubnetworksService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.targetGrpcProxies](/compute/docs/reference/rest/beta/targetGrpcProxies)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.TargetGrpcProxiesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.TargetGrpcProxiesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.TargetGrpcProxiesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.TargetGrpcProxiesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.TargetGrpcProxiesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.TargetGrpcProxiesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.targetHttpProxies](/compute/docs/reference/rest/beta/targetHttpProxies)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.TargetHttpProxiesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.TargetHttpProxiesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.TargetHttpProxiesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.TargetHttpProxiesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.TargetHttpProxiesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.TargetHttpProxiesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setUrlMap` | The method `compute.beta.TargetHttpProxiesService.SetUrlMap` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.TargetHttpProxiesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.targetHttpsProxies](/compute/docs/reference/rest/beta/targetHttpsProxies)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.TargetHttpsProxiesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.TargetHttpsProxiesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.TargetHttpsProxiesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.TargetHttpsProxiesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.TargetHttpsProxiesService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.TargetHttpsProxiesService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `setCertificateMap` | The method `compute.beta.TargetHttpsProxiesService.SetCertificateMap` is not available in Google Cloud Dedicated in Germany. |
| `setQuicOverride` | The method `compute.beta.TargetHttpsProxiesService.SetQuicOverride` is not available in Google Cloud Dedicated in Germany. |
| `setSslCertificates` | The method `compute.beta.TargetHttpsProxiesService.SetSslCertificates` is not available in Google Cloud Dedicated in Germany. |
| `setSslPolicy` | The method `compute.beta.TargetHttpsProxiesService.SetSslPolicy` is not available in Google Cloud Dedicated in Germany. |
| `setUrlMap` | The method `compute.beta.TargetHttpsProxiesService.SetUrlMap` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.TargetHttpsProxiesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.targetInstances](/compute/docs/reference/rest/beta/targetInstances)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.TargetInstancesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.TargetInstancesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.TargetInstancesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.TargetInstancesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.TargetInstancesService.List` is not available in Google Cloud Dedicated in Germany. |
| `setSecurityPolicy` | The method `compute.beta.TargetInstancesService.SetSecurityPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.TargetInstancesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.targetPools](/compute/docs/reference/rest/beta/targetPools)

| Methods | |
| --- | --- |
| `addHealthCheck` | The method `compute.beta.TargetPoolsService.AddHealthCheck` is not available in Google Cloud Dedicated in Germany. |
| `addInstance` | The method `compute.beta.TargetPoolsService.AddInstance` is not available in Google Cloud Dedicated in Germany. |
| `aggregatedList` | The method `compute.beta.TargetPoolsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.TargetPoolsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.TargetPoolsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getHealth` | The method `compute.beta.TargetPoolsService.GetHealth` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.TargetPoolsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.TargetPoolsService.List` is not available in Google Cloud Dedicated in Germany. |
| `removeHealthCheck` | The method `compute.beta.TargetPoolsService.RemoveHealthCheck` is not available in Google Cloud Dedicated in Germany. |
| `removeInstance` | The method `compute.beta.TargetPoolsService.RemoveInstance` is not available in Google Cloud Dedicated in Germany. |
| `setBackup` | The method `compute.beta.TargetPoolsService.SetBackup` is not available in Google Cloud Dedicated in Germany. |
| `setSecurityPolicy` | The method `compute.beta.TargetPoolsService.SetSecurityPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.TargetPoolsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.targetSslProxies](/compute/docs/reference/rest/beta/targetSslProxies)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.TargetSslProxiesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.TargetSslProxiesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.TargetSslProxiesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.TargetSslProxiesService.List` is not available in Google Cloud Dedicated in Germany. |
| `setBackendService` | The method `compute.beta.TargetSslProxiesService.SetBackendService` is not available in Google Cloud Dedicated in Germany. |
| `setCertificateMap` | The method `compute.beta.TargetSslProxiesService.SetCertificateMap` is not available in Google Cloud Dedicated in Germany. |
| `setProxyHeader` | The method `compute.beta.TargetSslProxiesService.SetProxyHeader` is not available in Google Cloud Dedicated in Germany. |
| `setSslCertificates` | The method `compute.beta.TargetSslProxiesService.SetSslCertificates` is not available in Google Cloud Dedicated in Germany. |
| `setSslPolicy` | The method `compute.beta.TargetSslProxiesService.SetSslPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.TargetSslProxiesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.targetTcpProxies](/compute/docs/reference/rest/beta/targetTcpProxies)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.TargetTcpProxiesService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.TargetTcpProxiesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.TargetTcpProxiesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.TargetTcpProxiesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.TargetTcpProxiesService.List` is not available in Google Cloud Dedicated in Germany. |
| `setBackendService` | The method `compute.beta.TargetTcpProxiesService.SetBackendService` is not available in Google Cloud Dedicated in Germany. |
| `setProxyHeader` | The method `compute.beta.TargetTcpProxiesService.SetProxyHeader` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.TargetTcpProxiesService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.targetVpnGateways](/compute/docs/reference/rest/beta/targetVpnGateways)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.TargetVpnGatewaysService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.TargetVpnGatewaysService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.TargetVpnGatewaysService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.TargetVpnGatewaysService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.TargetVpnGatewaysService.List` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.TargetVpnGatewaysService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.TargetVpnGatewaysService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.urlMaps](/compute/docs/reference/rest/beta/urlMaps)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.UrlMapsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.UrlMapsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.UrlMapsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.UrlMapsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `invalidateCache` | The method `compute.beta.UrlMapsService.InvalidateCache` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.UrlMapsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.UrlMapsService.Patch` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.UrlMapsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.UrlMapsService.Update` is not available in Google Cloud Dedicated in Germany. |
| `validate` | The method `compute.beta.UrlMapsService.Validate` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.vpnGateways](/compute/docs/reference/rest/beta/vpnGateways)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.VpnGatewaysService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.VpnGatewaysService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.VpnGatewaysService.Get` is not available in Google Cloud Dedicated in Germany. |
| `getStatus` | The method `compute.beta.VpnGatewaysService.GetStatus` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.VpnGatewaysService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.VpnGatewaysService.List` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.VpnGatewaysService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.VpnGatewaysService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.vpnTunnels](/compute/docs/reference/rest/beta/vpnTunnels)

| Methods | |
| --- | --- |
| `aggregatedList` | The method `compute.beta.VpnTunnelsService.AggregatedList` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `compute.beta.VpnTunnelsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.VpnTunnelsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.VpnTunnelsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.VpnTunnelsService.List` is not available in Google Cloud Dedicated in Germany. |
| `setLabels` | The method `compute.beta.VpnTunnelsService.SetLabels` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `compute.beta.VpnTunnelsService.TestPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.wireGroups](/compute/docs/reference/rest/beta/wireGroups)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.WireGroupsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.WireGroupsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.WireGroupsService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.WireGroupsService.List` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `compute.beta.WireGroupsService.Patch` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.zoneOperations](/compute/docs/reference/rest/beta/zoneOperations)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.ZoneOperationsService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.ZoneOperationsService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.ZoneOperationsService.List` is not available in Google Cloud Dedicated in Germany. |
| `wait` | The method `compute.beta.ZoneOperationsService.Wait` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.zoneVmExtensionPolicies](/compute/docs/reference/rest/beta/zoneVmExtensionPolicies)

| Methods | |
| --- | --- |
| `delete` | The method `compute.beta.ZoneVmExtensionPoliciesService.Delete` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `compute.beta.ZoneVmExtensionPoliciesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `insert` | The method `compute.beta.ZoneVmExtensionPoliciesService.Insert` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.ZoneVmExtensionPoliciesService.List` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `compute.beta.ZoneVmExtensionPoliciesService.Update` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [beta.zones](/compute/docs/reference/rest/beta/zones)

| Methods | |
| --- | --- |
| `get` | The method `compute.beta.ZonesService.Get` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `compute.beta.ZonesService.List` is not available in Google Cloud Dedicated in Germany. |