# Identity and Access Management (IAM) API

Source: https://berlin.devsitetest.how/iam/docs/reference/rest
Last updated: 2026-10-21

Manages identity and access control for Google Cloud Dedicated Platform resources, including the creation of service accounts, which you can use to authenticate to Google Cloud Dedicated and make API calls.

- [REST Resource: v2beta.policies](#v2beta.policies)

- [REST Resource: v2beta.policies.operations](#v2beta.policies.operations)

- [REST Resource: v2.policies](#v2.policies)

- [REST Resource: v2.policies.operations](#v2.policies.operations)

- [REST Resource: v1beta.projects.locations.workloadIdentityPools](#v1beta.projects.locations.workloadIdentityPools)

- [REST Resource: v1beta.projects.locations.workloadIdentityPools.operations](#v1beta.projects.locations.workloadIdentityPools.operations)

- [REST Resource: v1beta.projects.locations.workloadIdentityPools.providers](#v1beta.projects.locations.workloadIdentityPools.providers)

- [REST Resource: v1beta.projects.locations.workloadIdentityPools.providers.operations](#v1beta.projects.locations.workloadIdentityPools.providers.operations)

- [REST Resource: v1.iamPolicies](#v1.iamPolicies)

- [REST Resource: v1.locations.workforcePools](#v1.locations.workforcePools)

- [REST Resource: v1.locations.workforcePools.operations](#v1.locations.workforcePools.operations)

- [REST Resource: v1.locations.workforcePools.providers](#v1.locations.workforcePools.providers)

- [REST Resource: v1.locations.workforcePools.providers.keys](#v1.locations.workforcePools.providers.keys)

- [REST Resource: v1.locations.workforcePools.providers.operations](#v1.locations.workforcePools.providers.operations)

- [REST Resource: v1.locations.workforcePools.subjects](#v1.locations.workforcePools.subjects)

- [REST Resource: v1.organizations.roles](#v1.organizations.roles)

- [REST Resource: v1.permissions](#v1.permissions)

- [REST Resource: v1.projects.locations.oauthClients](#v1.projects.locations.oauthClients)

- [REST Resource: v1.projects.locations.oauthClients.credentials](#v1.projects.locations.oauthClients.credentials)

- [REST Resource: v1.projects.locations.workloadIdentityPools](#v1.projects.locations.workloadIdentityPools)

- [REST Resource: v1.projects.locations.workloadIdentityPools.namespaces](#v1.projects.locations.workloadIdentityPools.namespaces)

- [REST Resource: v1.projects.locations.workloadIdentityPools.namespaces.managedIdentities](#v1.projects.locations.workloadIdentityPools.namespaces.managedIdentities)

- [REST Resource: v1.projects.locations.workloadIdentityPools.namespaces.managedIdentities.operations](#v1.projects.locations.workloadIdentityPools.namespaces.managedIdentities.operations)

- [REST Resource: v1.projects.locations.workloadIdentityPools.namespaces.operations](#v1.projects.locations.workloadIdentityPools.namespaces.operations)

- [REST Resource: v1.projects.locations.workloadIdentityPools.operations](#v1.projects.locations.workloadIdentityPools.operations)

- [REST Resource: v1.projects.locations.workloadIdentityPools.providers](#v1.projects.locations.workloadIdentityPools.providers)

- [REST Resource: v1.projects.locations.workloadIdentityPools.providers.keys](#v1.projects.locations.workloadIdentityPools.providers.keys)

- [REST Resource: v1.projects.locations.workloadIdentityPools.providers.operations](#v1.projects.locations.workloadIdentityPools.providers.operations)

- [REST Resource: v1.projects.roles](#v1.projects.roles)

- [REST Resource: v1.projects.serviceAccounts](#v1.projects.serviceAccounts)

- [REST Resource: v1.projects.serviceAccounts.keys](#v1.projects.serviceAccounts.keys)

- [REST Resource: v1.roles](#v1.roles)

## Service: iam.googleapis.com

To call this service, we recommend that you use the Google-provided [client libraries](https://berlin.devsitetest.how/apis/docs/client-libraries-explained). If your application needs to use your own libraries to call this service, use the following information when you make the API requests.

### Discovery document

A [Discovery Document](https://apis-berlin-build0.goog/discovery/v1/reference/apis) is a machine-readable specification for describing and consuming REST APIs. It is used to build client libraries, IDE plugins, and other tools that interact with Google APIs. One service may provide multiple discovery documents. This service provides the following discovery documents:

- [https://iam.apis-berlin-build0.goog/$discovery/rest?version=v2](https://iam.apis-berlin-build0.goog/$discovery/rest?version=v2)

- [https://iam.apis-berlin-build0.goog/$discovery/rest?version=v2beta](https://iam.apis-berlin-build0.goog/$discovery/rest?version=v2beta)

- [https://iam.apis-berlin-build0.goog/$discovery/rest?version=v1](https://iam.apis-berlin-build0.goog/$discovery/rest?version=v1)

- [https://iam.apis-berlin-build0.goog/$discovery/rest?version=v1beta](https://iam.apis-berlin-build0.goog/$discovery/rest?version=v1beta)

### Service endpoint

A [service endpoint](https://berlin.devsitetest.how/apis/design/glossary#api_service_endpoint) is a base URL that specifies the network address of an API service. One service might have multiple service endpoints. This service has the following service endpoint and all URIs below are relative to this service endpoint:

- `https://iam.apis-berlin-build0.goog`

## REST Resource: [v2beta.policies](/iam/docs/reference/rest/v2beta/policies)

| Methods | |
| --- | --- |
| `createPolicy` | `POST /v2beta/{parent=policies/*/*}` Creates a policy. |
| `delete` | `DELETE /v2beta/{name=policies/*/*/*}` Deletes a policy. |
| `get` | `GET /v2beta/{name=policies/*/*/*}` Gets a policy. |
| `listPolicies` | `GET /v2beta/{parent=policies/*/*}` Retrieves the policies of the specified kind that are attached to a resource. |
| `update` | `PUT /v2beta/{policy.name=policies/*/*/*}` Updates the specified policy. |

## REST Resource: [v2beta.policies.operations](/iam/docs/reference/rest/v2beta/policies.operations)

| Methods | |
| --- | --- |
| `get` | `GET /v2beta/{name=policies/*/*/*/operations/*}` Gets the latest state of a long-running operation. |

## REST Resource: [v2.policies](/iam/docs/reference/rest/v2/policies)

| Methods | |
| --- | --- |
| `createPolicy` | `POST /v2/{parent=policies/*/*}` Creates a policy. |
| `delete` | `DELETE /v2/{name=policies/*/*/*}` Deletes a policy. |
| `get` | `GET /v2/{name=policies/*/*/*}` Gets a policy. |
| `listPolicies` | `GET /v2/{parent=policies/*/*}` Retrieves the policies of the specified kind that are attached to a resource. |
| `update` | `PUT /v2/{policy.name=policies/*/*/*}` Updates the specified policy. |

## REST Resource: [v2.policies.operations](/iam/docs/reference/rest/v2/policies.operations)

| Methods | |
| --- | --- |
| `get` | `GET /v2/{name=policies/*/*/*/operations/*}` Gets the latest state of a long-running operation. |

## REST Resource: [v1beta.projects.locations.workloadIdentityPools](/iam/docs/reference/rest/v1beta/projects.locations.workloadIdentityPools)

| Methods | |
| --- | --- |
| `create` | The method `google.iam.v1beta.WorkloadIdentityPools.CreateWorkloadIdentityPool` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.iam.v1beta.WorkloadIdentityPools.DeleteWorkloadIdentityPool` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.iam.v1beta.WorkloadIdentityPools.GetWorkloadIdentityPool` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.iam.v1beta.WorkloadIdentityPools.ListWorkloadIdentityPools` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.iam.v1beta.WorkloadIdentityPools.UpdateWorkloadIdentityPool` is not available in Google Cloud Dedicated in Germany. |
| `undelete` | The method `google.iam.v1beta.WorkloadIdentityPools.UndeleteWorkloadIdentityPool` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1beta.projects.locations.workloadIdentityPools.operations](/iam/docs/reference/rest/v1beta/projects.locations.workloadIdentityPools.operations)

| Methods | |
| --- | --- |
| `get` | `GET /v1beta/{name=projects/*/locations/*/workloadIdentityPools/*/operations/*}` Gets the latest state of a long-running operation. |

## REST Resource: [v1beta.projects.locations.workloadIdentityPools.providers](/iam/docs/reference/rest/v1beta/projects.locations.workloadIdentityPools.providers)

| Methods | |
| --- | --- |
| `create` | The method `google.iam.v1beta.WorkloadIdentityPools.CreateWorkloadIdentityPoolProvider` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.iam.v1beta.WorkloadIdentityPools.DeleteWorkloadIdentityPoolProvider` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.iam.v1beta.WorkloadIdentityPools.GetWorkloadIdentityPoolProvider` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.iam.v1beta.WorkloadIdentityPools.ListWorkloadIdentityPoolProviders` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.iam.v1beta.WorkloadIdentityPools.UpdateWorkloadIdentityPoolProvider` is not available in Google Cloud Dedicated in Germany. |
| `undelete` | The method `google.iam.v1beta.WorkloadIdentityPools.UndeleteWorkloadIdentityPoolProvider` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1beta.projects.locations.workloadIdentityPools.providers.operations](/iam/docs/reference/rest/v1beta/projects.locations.workloadIdentityPools.providers.operations)

| Methods | |
| --- | --- |
| `get` | `GET /v1beta/{name=projects/*/locations/*/workloadIdentityPools/*/providers/*/operations/*}` Gets the latest state of a long-running operation. |

## REST Resource: [v1.iamPolicies](/iam/docs/reference/rest/v1/iamPolicies)

| Methods | |
| --- | --- |
| `lintPolicy` | `POST /v1/iamPolicies:lintPolicy` Lints, or validates, an IAM policy. |
| `queryAuditableServices` | `POST /v1/iamPolicies:queryAuditableServices` Returns a list of services that allow you to opt into audit logs that are not generated by default. |

## REST Resource: [v1.locations.workforcePools](/iam/docs/reference/rest/v1/locations.workforcePools)

| Methods | |
| --- | --- |
| `create` | `POST /v1/{location=locations/*}/workforcePools` Creates a new `WorkforcePool`. |
| `delete` | `DELETE /v1/{name=locations/*/workforcePools/*}` Deletes a `WorkforcePool`. |
| `get` | `GET /v1/{name=locations/*/workforcePools/*}` Gets an individual `WorkforcePool`. |
| `getIamPolicy` | `POST /v1/{resource=locations/*/workforcePools/*}:getIamPolicy` Gets IAM policies on a `WorkforcePool`. |
| `list` | `GET /v1/{location=locations/*}/workforcePools` Lists all non-deleted `WorkforcePool`s under the specified parent. |
| `patch` | `PATCH /v1/{workforcePool.name=locations/*/workforcePools/*}` Updates an existing `WorkforcePool`. |
| `setIamPolicy` | `POST /v1/{resource=locations/*/workforcePools/*}:setIamPolicy` Sets IAM policies on a `WorkforcePool`. |
| `testIamPermissions` | `POST /v1/{resource=locations/*/workforcePools/*}:testIamPermissions` Returns the caller's permissions on the `WorkforcePool`. |
| `undelete` | `POST /v1/{name=locations/*/workforcePools/*}:undelete` Undeletes a `WorkforcePool`, as long as it was deleted fewer than 30 days ago. |

## REST Resource: [v1.locations.workforcePools.operations](/iam/docs/reference/rest/v1/locations.workforcePools.operations)

| Methods | |
| --- | --- |
| `get` | `GET /v1/{name=locations/*/workforcePools/*/operations/*}` Gets the latest state of a long-running operation. |

## REST Resource: [v1.locations.workforcePools.providers](/iam/docs/reference/rest/v1/locations.workforcePools.providers)

| Methods | |
| --- | --- |
| `create` | `POST /v1/{parent=locations/*/workforcePools/*}/providers` Creates a new `WorkforcePoolProvider` in a `WorkforcePool`. |
| `delete` | `DELETE /v1/{name=locations/*/workforcePools/*/providers/*}` Deletes a `WorkforcePoolProvider`. |
| `get` | `GET /v1/{name=locations/*/workforcePools/*/providers/*}` Gets an individual `WorkforcePoolProvider`. |
| `list` | `GET /v1/{parent=locations/*/workforcePools/*}/providers` Lists all non-deleted `WorkforcePoolProvider`s in a `WorkforcePool`. |
| `patch` | `PATCH /v1/{workforcePoolProvider.name=locations/*/workforcePools/*/providers/*}` Updates an existing `WorkforcePoolProvider`. |
| `undelete` | `POST /v1/{name=locations/*/workforcePools/*/providers/*}:undelete` Undeletes a `WorkforcePoolProvider`, as long as it was deleted fewer than 30 days ago. |

## REST Resource: [v1.locations.workforcePools.providers.keys](/iam/docs/reference/rest/v1/locations.workforcePools.providers.keys)

| Methods | |
| --- | --- |
| `create` | `POST /v1/{parent=locations/*/workforcePools/*/providers/*}/keys` Creates a new `WorkforcePoolProviderKey` in a `WorkforcePoolProvider`. |
| `delete` | `DELETE /v1/{name=locations/*/workforcePools/*/providers/*/keys/*}` Deletes a `WorkforcePoolProviderKey`. |
| `get` | `GET /v1/{name=locations/*/workforcePools/*/providers/*/keys/*}` Gets a `WorkforcePoolProviderKey`. |
| `list` | `GET /v1/{parent=locations/*/workforcePools/*/providers/*}/keys` Lists all non-deleted `WorkforcePoolProviderKey`s in a `WorkforcePoolProvider`. |
| `undelete` | `POST /v1/{name=locations/*/workforcePools/*/providers/*/keys/*}:undelete` Undeletes a `WorkforcePoolProviderKey`, as long as it was deleted fewer than 30 days ago. |

## REST Resource: [v1.locations.workforcePools.providers.operations](/iam/docs/reference/rest/v1/locations.workforcePools.providers.operations)

| Methods | |
| --- | --- |
| `get` | `GET /v1/{name=locations/*/workforcePools/*/providers/*/operations/*}` Gets the latest state of a long-running operation. |

## REST Resource: [v1.locations.workforcePools.subjects](/iam/docs/reference/rest/v1/locations.workforcePools.subjects)

| Methods | |
| --- | --- |
| `delete` | `DELETE /v1/{name=locations/*/workforcePools/*/subjects/*}` Deletes a `WorkforcePoolSubject`. |
| `undelete` | `POST /v1/{name=locations/*/workforcePools/*/subjects/*}:undelete` Undeletes a `WorkforcePoolSubject`, as long as it was deleted fewer than 30 days ago. |
| `revokeSessions` | The method `google.iam.admin.v1.WorkforcePools.RevokeWorkforcePoolSubjectSessions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.organizations.roles](/iam/docs/reference/rest/v1/organizations.roles)

| Methods | |
| --- | --- |
| `create` | `POST /v1/{parent=organizations/*}/roles` Creates a new custom `Role`. |
| `delete` | `DELETE /v1/{name=organizations/*/roles/*}` Deletes a custom `Role`. |
| `get` | `GET /v1/{name=organizations/*/roles/*}` Gets the definition of a `Role`. |
| `list` | `GET /v1/{parent=organizations/*}/roles` Lists every predefined `Role` that IAM supports, or every custom role that is defined for an organization or project. |
| `patch` | `PATCH /v1/{name=organizations/*/roles/*}` Updates the definition of a custom `Role`. |
| `undelete` | `POST /v1/{name=organizations/*/roles/*}:undelete` Undeletes a custom `Role`. |

## REST Resource: [v1.permissions](/iam/docs/reference/rest/v1/permissions)

| Methods | |
| --- | --- |
| `queryTestablePermissions` | `POST /v1/permissions:queryTestablePermissions` Lists every permission that you can test on a resource. |

## REST Resource: [v1.projects.locations.oauthClients](/iam/docs/reference/rest/v1/projects.locations.oauthClients)

| Methods | |
| --- | --- |
| `create` | The method `google.iam.admin.v1.OauthClients.CreateOauthClient` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.iam.admin.v1.OauthClients.DeleteOauthClient` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.iam.admin.v1.OauthClients.GetOauthClient` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.iam.admin.v1.OauthClients.ListOauthClients` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.iam.admin.v1.OauthClients.UpdateOauthClient` is not available in Google Cloud Dedicated in Germany. |
| `undelete` | The method `google.iam.admin.v1.OauthClients.UndeleteOauthClient` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects.locations.oauthClients.credentials](/iam/docs/reference/rest/v1/projects.locations.oauthClients.credentials)

| Methods | |
| --- | --- |
| `create` | The method `google.iam.admin.v1.OauthClients.CreateOauthClientCredential` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.iam.admin.v1.OauthClients.DeleteOauthClientCredential` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.iam.admin.v1.OauthClients.GetOauthClientCredential` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.iam.admin.v1.OauthClients.ListOauthClientCredentials` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.iam.admin.v1.OauthClients.UpdateOauthClientCredential` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects.locations.workloadIdentityPools](/iam/docs/reference/rest/v1/projects.locations.workloadIdentityPools)

| Methods | |
| --- | --- |
| `addAttestationRule` | The method `google.iam.v1.WorkloadIdentityPools.AddAttestationRule` is not available in Google Cloud Dedicated in Germany. |
| `create` | The method `google.iam.v1.WorkloadIdentityPools.CreateWorkloadIdentityPool` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.iam.v1.WorkloadIdentityPools.DeleteWorkloadIdentityPool` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.iam.v1.WorkloadIdentityPools.GetWorkloadIdentityPool` is not available in Google Cloud Dedicated in Germany. |
| `getIamPolicy` | The method `google.iam.v1.WorkloadIdentityPools.GetIamPolicy` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.iam.v1.WorkloadIdentityPools.ListWorkloadIdentityPools` is not available in Google Cloud Dedicated in Germany. |
| `listAttestationRules` | The method `google.iam.v1.WorkloadIdentityPools.ListAttestationRules` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.iam.v1.WorkloadIdentityPools.UpdateWorkloadIdentityPool` is not available in Google Cloud Dedicated in Germany. |
| `removeAttestationRule` | The method `google.iam.v1.WorkloadIdentityPools.RemoveAttestationRule` is not available in Google Cloud Dedicated in Germany. |
| `setAttestationRules` | The method `google.iam.v1.WorkloadIdentityPools.SetAttestationRules` is not available in Google Cloud Dedicated in Germany. |
| `setIamPolicy` | The method `google.iam.v1.WorkloadIdentityPools.SetIamPolicy` is not available in Google Cloud Dedicated in Germany. |
| `testIamPermissions` | The method `google.iam.v1.WorkloadIdentityPools.TestIamPermissions` is not available in Google Cloud Dedicated in Germany. |
| `undelete` | The method `google.iam.v1.WorkloadIdentityPools.UndeleteWorkloadIdentityPool` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects.locations.workloadIdentityPools.namespaces](/iam/docs/reference/rest/v1/projects.locations.workloadIdentityPools.namespaces)

| Methods | |
| --- | --- |
| `create` | The method `google.iam.v1.WorkloadIdentityPools.CreateWorkloadIdentityPoolNamespace` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.iam.v1.WorkloadIdentityPools.DeleteWorkloadIdentityPoolNamespace` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.iam.v1.WorkloadIdentityPools.GetWorkloadIdentityPoolNamespace` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.iam.v1.WorkloadIdentityPools.ListWorkloadIdentityPoolNamespaces` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.iam.v1.WorkloadIdentityPools.UpdateWorkloadIdentityPoolNamespace` is not available in Google Cloud Dedicated in Germany. |
| `undelete` | The method `google.iam.v1.WorkloadIdentityPools.UndeleteWorkloadIdentityPoolNamespace` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects.locations.workloadIdentityPools.namespaces.managedIdentities](/iam/docs/reference/rest/v1/projects.locations.workloadIdentityPools.namespaces.managedIdentities)

| Methods | |
| --- | --- |
| `addAttestationRule` | The method `google.iam.v1.WorkloadIdentityPools.AddAttestationRule` is not available in Google Cloud Dedicated in Germany. |
| `create` | The method `google.iam.v1.WorkloadIdentityPools.CreateWorkloadIdentityPoolManagedIdentity` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.iam.v1.WorkloadIdentityPools.DeleteWorkloadIdentityPoolManagedIdentity` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.iam.v1.WorkloadIdentityPools.GetWorkloadIdentityPoolManagedIdentity` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.iam.v1.WorkloadIdentityPools.ListWorkloadIdentityPoolManagedIdentities` is not available in Google Cloud Dedicated in Germany. |
| `listAttestationRules` | The method `google.iam.v1.WorkloadIdentityPools.ListAttestationRules` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.iam.v1.WorkloadIdentityPools.UpdateWorkloadIdentityPoolManagedIdentity` is not available in Google Cloud Dedicated in Germany. |
| `removeAttestationRule` | The method `google.iam.v1.WorkloadIdentityPools.RemoveAttestationRule` is not available in Google Cloud Dedicated in Germany. |
| `setAttestationRules` | The method `google.iam.v1.WorkloadIdentityPools.SetAttestationRules` is not available in Google Cloud Dedicated in Germany. |
| `undelete` | The method `google.iam.v1.WorkloadIdentityPools.UndeleteWorkloadIdentityPoolManagedIdentity` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects.locations.workloadIdentityPools.namespaces.managedIdentities.operations](/iam/docs/reference/rest/v1/projects.locations.workloadIdentityPools.namespaces.managedIdentities.operations)

| Methods | |
| --- | --- |
| `get` | `GET /v1/{name=projects/*/locations/*/workloadIdentityPools/*/namespaces/*/managedIdentities/*/operations/*}` Gets the latest state of a long-running operation. |

## REST Resource: [v1.projects.locations.workloadIdentityPools.namespaces.operations](/iam/docs/reference/rest/v1/projects.locations.workloadIdentityPools.namespaces.operations)

| Methods | |
| --- | --- |
| `get` | `GET /v1/{name=projects/*/locations/*/workloadIdentityPools/*/namespaces/*/operations/*}` Gets the latest state of a long-running operation. |

## REST Resource: [v1.projects.locations.workloadIdentityPools.operations](/iam/docs/reference/rest/v1/projects.locations.workloadIdentityPools.operations)

| Methods | |
| --- | --- |
| `get` | `GET /v1/{name=projects/*/locations/*/workloadIdentityPools/*/operations/*}` Gets the latest state of a long-running operation. |

## REST Resource: [v1.projects.locations.workloadIdentityPools.providers](/iam/docs/reference/rest/v1/projects.locations.workloadIdentityPools.providers)

| Methods | |
| --- | --- |
| `create` | The method `google.iam.v1.WorkloadIdentityPools.CreateWorkloadIdentityPoolProvider` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.iam.v1.WorkloadIdentityPools.DeleteWorkloadIdentityPoolProvider` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.iam.v1.WorkloadIdentityPools.GetWorkloadIdentityPoolProvider` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.iam.v1.WorkloadIdentityPools.ListWorkloadIdentityPoolProviders` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.iam.v1.WorkloadIdentityPools.UpdateWorkloadIdentityPoolProvider` is not available in Google Cloud Dedicated in Germany. |
| `undelete` | The method `google.iam.v1.WorkloadIdentityPools.UndeleteWorkloadIdentityPoolProvider` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects.locations.workloadIdentityPools.providers.keys](/iam/docs/reference/rest/v1/projects.locations.workloadIdentityPools.providers.keys)

| Methods | |
| --- | --- |
| `create` | The method `google.iam.v1.WorkloadIdentityPools.CreateWorkloadIdentityPoolProviderKey` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.iam.v1.WorkloadIdentityPools.DeleteWorkloadIdentityPoolProviderKey` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.iam.v1.WorkloadIdentityPools.GetWorkloadIdentityPoolProviderKey` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.iam.v1.WorkloadIdentityPools.ListWorkloadIdentityPoolProviderKeys` is not available in Google Cloud Dedicated in Germany. |
| `undelete` | The method `google.iam.v1.WorkloadIdentityPools.UndeleteWorkloadIdentityPoolProviderKey` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects.locations.workloadIdentityPools.providers.operations](/iam/docs/reference/rest/v1/projects.locations.workloadIdentityPools.providers.operations)

| Methods | |
| --- | --- |
| `get` | `GET /v1/{name=projects/*/locations/*/workloadIdentityPools/*/providers/*/operations/*}` Gets the latest state of a long-running operation. |

## REST Resource: [v1.projects.roles](/iam/docs/reference/rest/v1/projects.roles)

| Methods | |
| --- | --- |
| `create` | `POST /v1/{parent=projects/*}/roles` Creates a new custom `Role`. |
| `delete` | `DELETE /v1/{name=projects/*/roles/*}` Deletes a custom `Role`. |
| `get` | `GET /v1/{name=projects/*/roles/*}` Gets the definition of a `Role`. |
| `list` | `GET /v1/{parent=projects/*}/roles` Lists every predefined `Role` that IAM supports, or every custom role that is defined for an organization or project. |
| `patch` | `PATCH /v1/{name=projects/*/roles/*}` Updates the definition of a custom `Role`. |
| `undelete` | `POST /v1/{name=projects/*/roles/*}:undelete` Undeletes a custom `Role`. |

## REST Resource: [v1.projects.serviceAccounts](/iam/docs/reference/rest/v1/projects.serviceAccounts)

| Methods | |
| --- | --- |
| `create` | `POST /v1/{name=projects/*}/serviceAccounts` Creates a `ServiceAccount`. |
| `delete` | `DELETE /v1/{name=projects/*/serviceAccounts/*}` Deletes a `ServiceAccount`. |
| `disable` | `POST /v1/{name=projects/*/serviceAccounts/*}:disable` Disables a `ServiceAccount` immediately. |
| `enable` | `POST /v1/{name=projects/*/serviceAccounts/*}:enable` Enables a `ServiceAccount` that was disabled by `DisableServiceAccount`. |
| `get` | `GET /v1/{name=projects/*/serviceAccounts/*}` Gets a `ServiceAccount`. |
| `getIamPolicy` | `POST /v1/{resource=projects/*/serviceAccounts/*}:getIamPolicy` Gets the IAM policy that is attached to a `ServiceAccount`. |
| `list` | `GET /v1/{name=projects/*}/serviceAccounts` Lists every `ServiceAccount` that belongs to a specific project. |
| `patch` | `PATCH /v1/{serviceAccount.name=projects/*/serviceAccounts/*}` Patches a `ServiceAccount`. |
| `setIamPolicy` | `POST /v1/{resource=projects/*/serviceAccounts/*}:setIamPolicy` Sets the IAM policy that is attached to a `ServiceAccount`. |
| `signBlob **(deprecated)**` | `POST /v1/{name=projects/*/serviceAccounts/*}:signBlob` Signs a blob using the system-managed private key for a `ServiceAccount`. |
| `signJwt **(deprecated)**` | `POST /v1/{name=projects/*/serviceAccounts/*}:signJwt` Signs a JSON Web Token (JWT) using the system-managed private key for a `ServiceAccount`. |
| `testIamPermissions` | `POST /v1/{resource=projects/*/serviceAccounts/*}:testIamPermissions` Tests whether the caller has the specified permissions on a `ServiceAccount`. |
| `undelete` | `POST /v1/{name=projects/*/serviceAccounts/*}:undelete` Restores a deleted `ServiceAccount`. |
| `update` | `PUT /v1/{name=projects/*/serviceAccounts/*}` **Note:** We are in the process of deprecating this method. |

## REST Resource: [v1.projects.serviceAccounts.keys](/iam/docs/reference/rest/v1/projects.serviceAccounts.keys)

| Methods | |
| --- | --- |
| `create` | `POST /v1/{name=projects/*/serviceAccounts/*}/keys` Creates a `ServiceAccountKey`. |
| `delete` | `DELETE /v1/{name=projects/*/serviceAccounts/*/keys/*}` Deletes a `ServiceAccountKey`. |
| `disable` | `POST /v1/{name=projects/*/serviceAccounts/*/keys/*}:disable` Disable a `ServiceAccountKey`. |
| `enable` | `POST /v1/{name=projects/*/serviceAccounts/*/keys/*}:enable` Enable a `ServiceAccountKey`. |
| `get` | `GET /v1/{name=projects/*/serviceAccounts/*/keys/*}` Gets a `ServiceAccountKey`. |
| `list` | `GET /v1/{name=projects/*/serviceAccounts/*}/keys` Lists every `ServiceAccountKey` for a service account. |
| `upload` | `POST /v1/{name=projects/*/serviceAccounts/*}/keys:upload` Uploads the public key portion of a key pair that you manage, and associates the public key with a `ServiceAccount`. |

## REST Resource: [v1.roles](/iam/docs/reference/rest/v1/roles)

| Methods | |
| --- | --- |
| `get` | `GET /v1/{name=roles/*}` Gets the definition of a `Role`. |
| `list` | `GET /v1/roles` Lists every predefined `Role` that IAM supports, or every custom role that is defined for an organization or project. |
| `queryGrantableRoles` | `POST /v1/roles:queryGrantableRoles` Lists roles that can be granted on a Google Cloud Dedicated resource. |