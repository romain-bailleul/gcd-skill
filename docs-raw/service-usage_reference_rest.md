# Service Usage API

Source: https://berlin.devsitetest.how/service-usage/docs/reference/rest
Last updated: 2026-07-08

Enables services that service consumers want to use on Google Cloud Dedicated Platform, lists the available or enabled services, or disables services that service consumers no longer use.

- [REST Resource: v2beta.operations](#v2beta.operations)

- [REST Resource: v1beta1.operations](#v1beta1.operations)

- [REST Resource: v1beta1.services](#v1beta1.services)

- [REST Resource: v1beta1.services.consumerQuotaMetrics](#v1beta1.services.consumerQuotaMetrics)

- [REST Resource: v1beta1.services.consumerQuotaMetrics.limits](#v1beta1.services.consumerQuotaMetrics.limits)

- [REST Resource: v1beta1.services.consumerQuotaMetrics.limits.adminOverrides](#v1beta1.services.consumerQuotaMetrics.limits.adminOverrides)

- [REST Resource: v1beta1.services.consumerQuotaMetrics.limits.consumerOverrides](#v1beta1.services.consumerQuotaMetrics.limits.consumerOverrides)

- [REST Resource: v1.operations](#v1.operations)

- [REST Resource: v1.services](#v1.services)

## Service: serviceusage.googleapis.com

To call this service, we recommend that you use the Google-provided [client libraries](https://berlin.devsitetest.how/apis/docs/client-libraries-explained). If your application needs to use your own libraries to call this service, use the following information when you make the API requests.

### Discovery document

A [Discovery Document](https://apis-berlin-build0.goog/discovery/v1/reference/apis) is a machine-readable specification for describing and consuming REST APIs. It is used to build client libraries, IDE plugins, and other tools that interact with Google APIs. One service may provide multiple discovery documents. This service provides the following discovery documents:

- [https://serviceusage.apis-berlin-build0.goog/$discovery/rest?version=v2beta](https://serviceusage.apis-berlin-build0.goog/$discovery/rest?version=v2beta)

- [https://serviceusage.apis-berlin-build0.goog/$discovery/rest?version=v1](https://serviceusage.apis-berlin-build0.goog/$discovery/rest?version=v1)

- [https://serviceusage.apis-berlin-build0.goog/$discovery/rest?version=v1beta1](https://serviceusage.apis-berlin-build0.goog/$discovery/rest?version=v1beta1)

### Service endpoint

A [service endpoint](https://berlin.devsitetest.how/apis/design/glossary#api_service_endpoint) is a base URL that specifies the network address of an API service. One service might have multiple service endpoints. This service has the following service endpoint and all URIs below are relative to this service endpoint:

- `https://serviceusage.apis-berlin-build0.goog`

## REST Resource: [v2beta.operations](/service-usage/docs/reference/rest/v2beta/operations)

| Methods | |
| --- | --- |
| `get` | `GET /v2beta/{name=operations/*}` Gets the latest state of a long-running operation. |
| `list` | `GET /v2beta/operations` Lists operations that match the specified filter in the request. |

## REST Resource: [v1beta1.operations](/service-usage/docs/reference/rest/v1beta1/operations)

| Methods | |
| --- | --- |
| `get` | `GET /v1beta1/{name=operations/*}` Gets the latest state of a long-running operation. |
| `list` | `GET /v1beta1/operations` Lists operations that match the specified filter in the request. |

## REST Resource: [v1beta1.services](/service-usage/docs/reference/rest/v1beta1/services)

| Methods | |
| --- | --- |
| `batchEnable **(deprecated)**` | `POST /v1beta1/{parent=*/*}/services:batchEnable` Enables multiple services on a project. |
| `disable **(deprecated)**` | `POST /v1beta1/{name=*/*/services/*}:disable` Disables a service so that it can no longer be used with a project. |
| `enable **(deprecated)**` | `POST /v1beta1/{name=*/*/services/*}:enable` Enables a service so that it can be used with a project. |
| `generateServiceIdentity` | `POST /v1beta1/{parent=*/*/services/*}:generateServiceIdentity` Generates service identity for service. |
| `get **(deprecated)**` | `GET /v1beta1/{name=*/*/services/*}` Returns the service configuration and enabled state for a given service. |
| `list **(deprecated)**` | `GET /v1beta1/{parent=*/*}/services` Lists all services available to the specified project, and the current state of those services with respect to the project. |

## REST Resource: [v1beta1.services.consumerQuotaMetrics](/service-usage/docs/reference/rest/v1beta1/services.consumerQuotaMetrics)

| Methods | |
| --- | --- |
| `get` | The method `google.api.serviceusage.v1beta1.ServiceUsage.GetConsumerQuotaMetric` is not available in Google Cloud Dedicated in Germany. |
| `importAdminOverrides` | The method `google.api.serviceusage.v1beta1.ServiceUsage.ImportAdminOverrides` is not available in Google Cloud Dedicated in Germany. |
| `importConsumerOverrides` | The method `google.api.serviceusage.v1beta1.ServiceUsage.ImportConsumerOverrides` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.api.serviceusage.v1beta1.ServiceUsage.ListConsumerQuotaMetrics` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1beta1.services.consumerQuotaMetrics.limits](/service-usage/docs/reference/rest/v1beta1/services.consumerQuotaMetrics.limits)

| Methods | |
| --- | --- |
| `get` | The method `google.api.serviceusage.v1beta1.ServiceUsage.GetConsumerQuotaLimit` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1beta1.services.consumerQuotaMetrics.limits.adminOverrides](/service-usage/docs/reference/rest/v1beta1/services.consumerQuotaMetrics.limits.adminOverrides)

| Methods | |
| --- | --- |
| `create` | The method `google.api.serviceusage.v1beta1.ServiceUsage.CreateAdminOverride` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.api.serviceusage.v1beta1.ServiceUsage.DeleteAdminOverride` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.api.serviceusage.v1beta1.ServiceUsage.ListAdminOverrides` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.api.serviceusage.v1beta1.ServiceUsage.UpdateAdminOverride` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1beta1.services.consumerQuotaMetrics.limits.consumerOverrides](/service-usage/docs/reference/rest/v1beta1/services.consumerQuotaMetrics.limits.consumerOverrides)

| Methods | |
| --- | --- |
| `create` | The method `google.api.serviceusage.v1beta1.ServiceUsage.CreateConsumerOverride` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.api.serviceusage.v1beta1.ServiceUsage.DeleteConsumerOverride` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.api.serviceusage.v1beta1.ServiceUsage.ListConsumerOverrides` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.api.serviceusage.v1beta1.ServiceUsage.UpdateConsumerOverride` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.operations](/service-usage/docs/reference/rest/v1/operations)

| Methods | |
| --- | --- |
| `cancel` | `POST /v1/{name=operations/**}:cancel` Starts asynchronous cancellation on a long-running operation. |
| `delete` | `DELETE /v1/{name=operations/**}` Deletes a long-running operation. |
| `get` | `GET /v1/{name=operations/*}` Gets the latest state of a long-running operation. |
| `list` | `GET /v1/operations` Lists operations that match the specified filter in the request. |

## REST Resource: [v1.services](/service-usage/docs/reference/rest/v1/services)

| Methods | |
| --- | --- |
| `batchEnable` | `POST /v1/{parent=*/*}/services:batchEnable` Enable multiple services on a project. |
| `batchGet` | `GET /v1/{parent=*/*}/services:batchGet` Returns the service configurations and enabled states for a given list of services. |
| `disable` | `POST /v1/{name=*/*/services/*}:disable` Disable a service so that it can no longer be used with a project. |
| `enable` | `POST /v1/{name=*/*/services/*}:enable` Enable a service so that it can be used with a project. |
| `get` | `GET /v1/{name=*/*/services/*}` Returns the service configuration and enabled state for a given service. |
| `list` | `GET /v1/{parent=*/*}/services` List all services available to the specified project, and the current state of those services with respect to the project. |