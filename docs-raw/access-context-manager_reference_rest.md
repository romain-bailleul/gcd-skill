# Access Context Manager API

Source: https://berlin.devsitetest.how/access-context-manager/docs/reference/rest
Last updated: 2026-10-20

An API for setting attribute based access control to requests to Google Cloud Dedicated services.

- [REST Resource: v1.accessPolicies](#v1.accessPolicies)

- [REST Resource: v1.accessPolicies.accessLevels](#v1.accessPolicies.accessLevels)

- [REST Resource: v1.accessPolicies.authorizedOrgsDescs](#v1.accessPolicies.authorizedOrgsDescs)

- [REST Resource: v1.accessPolicies.servicePerimeters](#v1.accessPolicies.servicePerimeters)

- [REST Resource: v1.folders](#v1.folders)

- [REST Resource: v1.operations](#v1.operations)

- [REST Resource: v1.organizations.gcpUserAccessBindings](#v1.organizations.gcpUserAccessBindings)

- [REST Resource: v1.permissions](#v1.permissions)

- [REST Resource: v1.projects](#v1.projects)

- [REST Resource: v1.services](#v1.services)

## Service: accesscontextmanager.googleapis.com

To call this service, we recommend that you use the Google-provided [client libraries](https://berlin.devsitetest.how/apis/docs/client-libraries-explained). If your application needs to use your own libraries to call this service, use the following information when you make the API requests.

### Discovery document

A [Discovery Document](https://apis-berlin-build0.goog/discovery/v1/reference/apis) is a machine-readable specification for describing and consuming REST APIs. It is used to build client libraries, IDE plugins, and other tools that interact with Google APIs. One service may provide multiple discovery documents. This service provides the following discovery document:

- [https://accesscontextmanager.apis-berlin-build0.goog/$discovery/rest?version=v1](https://accesscontextmanager.apis-berlin-build0.goog/$discovery/rest?version=v1)

### Service endpoint

A [service endpoint](https://berlin.devsitetest.how/apis/design/glossary#api_service_endpoint) is a base URL that specifies the network address of an API service. One service might have multiple service endpoints. This service has the following service endpoint and all URIs below are relative to this service endpoint:

- `https://accesscontextmanager.apis-berlin-build0.goog`

## REST Resource: [v1.accessPolicies](/access-context-manager/docs/reference/rest/v1/accessPolicies)

| Methods | |
| --- | --- |
| `create` | `POST /v1/accessPolicies` Creates an access policy. |
| `delete` | `DELETE /v1/{name=accessPolicies/*}` Deletes an `access policy` based on the resource name. |
| `get` | `GET /v1/{name=accessPolicies/*}` Returns an `access policy` based on the name. |
| `getIamPolicy` | `POST /v1/{resource=accessPolicies/*}:getIamPolicy` Gets the IAM policy for the specified Access Context Manager `access policy`. |
| `list` | `GET /v1/accessPolicies` Lists all `access policies` in an organization. |
| `patch` | `PATCH /v1/{policy.name=accessPolicies/*}` Updates an `access policy`. |
| `setIamPolicy` | `POST /v1/{resource=accessPolicies/*}:setIamPolicy` Sets the IAM policy for the specified Access Context Manager `access policy`. |
| `testIamPermissions` | `POST /v1/{resource=accessPolicies/*}:testIamPermissions` Returns the IAM permissions that the caller has on the specified Access Context Manager resource. |

## REST Resource: [v1.accessPolicies.accessLevels](/access-context-manager/docs/reference/rest/v1/accessPolicies.accessLevels)

| Methods | |
| --- | --- |
| `create` | `POST /v1/{parent=accessPolicies/*}/accessLevels` Creates an `access level`. |
| `delete` | `DELETE /v1/{name=accessPolicies/*/accessLevels/*}` Deletes an `access level` based on the resource name. |
| `get` | `GET /v1/{name=accessPolicies/*/accessLevels/*}` Gets an `access level` based on the resource name. |
| `list` | `GET /v1/{parent=accessPolicies/*}/accessLevels` Lists all `access levels` for an access policy. |
| `patch` | `PATCH /v1/{accessLevel.name=accessPolicies/*/accessLevels/*}` Updates an `access level`. |
| `replaceAll` | `POST /v1/{parent=accessPolicies/*}/accessLevels:replaceAll` Replaces all existing `access levels` in an `access policy` with the `access levels` provided. |
| `testIamPermissions` | `POST /v1/{resource=accessPolicies/*/accessLevels/*}:testIamPermissions` Returns the IAM permissions that the caller has on the specified Access Context Manager resource. |

## REST Resource: [v1.accessPolicies.authorizedOrgsDescs](/access-context-manager/docs/reference/rest/v1/accessPolicies.authorizedOrgsDescs)

| Methods | |
| --- | --- |
| `create` | The method `google.identity.accesscontextmanager.v1.AccessContextManager.CreateAuthorizedOrgsDesc` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.identity.accesscontextmanager.v1.AccessContextManager.DeleteAuthorizedOrgsDesc` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.identity.accesscontextmanager.v1.AccessContextManager.GetAuthorizedOrgsDesc` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.identity.accesscontextmanager.v1.AccessContextManager.ListAuthorizedOrgsDescs` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.identity.accesscontextmanager.v1.AccessContextManager.UpdateAuthorizedOrgsDesc` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.accessPolicies.servicePerimeters](/access-context-manager/docs/reference/rest/v1/accessPolicies.servicePerimeters)

| Methods | |
| --- | --- |
| `commit` | `POST /v1/{parent=accessPolicies/*}/servicePerimeters:commit` Commits the dry-run specification for all the `service perimeters` in an `access policy`. |
| `create` | `POST /v1/{parent=accessPolicies/*}/servicePerimeters` Creates a `service perimeter`. |
| `delete` | `DELETE /v1/{name=accessPolicies/*/servicePerimeters/*}` Deletes a `service perimeter` based on the resource name. |
| `get` | `GET /v1/{name=accessPolicies/*/servicePerimeters/*}` Gets a `service perimeter` based on the resource name. |
| `list` | `GET /v1/{parent=accessPolicies/*}/servicePerimeters` Lists all `service perimeters` for an access policy. |
| `patch` | `PATCH /v1/{servicePerimeter.name=accessPolicies/*/servicePerimeters/*}` Updates a `service perimeter`. |
| `replaceAll` | `POST /v1/{parent=accessPolicies/*}/servicePerimeters:replaceAll` Replaces all existing `service perimeters` in an `access policy` with the `service perimeters` provided. |
| `testIamPermissions` | `POST /v1/{resource=accessPolicies/*/servicePerimeters/*}:testIamPermissions` Returns the IAM permissions that the caller has on the specified Access Context Manager resource. |

## REST Resource: [v1.folders](/access-context-manager/docs/reference/rest/v1/folders)

| Methods | |
| --- | --- |
| `lookupConfiguredServicePerimeter` | The method `google.identity.accesscontextmanager.v1.AccessContextManager.LookupConfiguredServicePerimeter` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.operations](/access-context-manager/docs/reference/rest/v1/operations)

| Methods | |
| --- | --- |
| `cancel` | `POST /v1/{name=operations/**}:cancel` Starts asynchronous cancellation on a long-running operation. |
| `delete` | `DELETE /v1/{name=operations/**}` Deletes a long-running operation. |
| `get` | `GET /v1/{name=operations/**}` Gets the latest state of a long-running operation. |
| `list` | `GET /v1/{name=operations}` Lists operations that match the specified filter in the request. |

## REST Resource: [v1.organizations.gcpUserAccessBindings](/access-context-manager/docs/reference/rest/v1/organizations.gcpUserAccessBindings)

| Methods | |
| --- | --- |
| `create` | The method `google.identity.accesscontextmanager.v1.AccessContextManager.CreateGcpUserAccessBinding` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.identity.accesscontextmanager.v1.AccessContextManager.DeleteGcpUserAccessBinding` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.identity.accesscontextmanager.v1.AccessContextManager.GetGcpUserAccessBinding` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.identity.accesscontextmanager.v1.AccessContextManager.ListGcpUserAccessBindings` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.identity.accesscontextmanager.v1.AccessContextManager.UpdateGcpUserAccessBinding` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.permissions](/access-context-manager/docs/reference/rest/v1/permissions)

| Methods | |
| --- | --- |
| `list` | The method `google.identity.accesscontextmanager.v1.AccessContextManager.ListSupportedPermissions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects](/access-context-manager/docs/reference/rest/v1/projects)

| Methods | |
| --- | --- |
| `lookupConfiguredServicePerimeter` | The method `google.identity.accesscontextmanager.v1.AccessContextManager.LookupConfiguredServicePerimeter` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.services](/access-context-manager/docs/reference/rest/v1/services)

| Methods | |
| --- | --- |
| `get` | `GET /v1/services/{name}` Returns a `VPC-SC supported service` based on the service name. |
| `list` | `GET /v1/services` Lists all `VPC-SC supported services`. |