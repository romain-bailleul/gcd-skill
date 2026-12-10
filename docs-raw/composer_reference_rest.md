# Cloud Composer API

Source: https://berlin.devsitetest.how/composer/docs/reference/rest
Last updated: 2025-12-16

Manages Apache Airflow environments on Google Cloud Platform.

- [REST Resource: v1.projects.locations.environments](#v1.projects.locations.environments)

- [REST Resource: v1.projects.locations.environments.userWorkloadsConfigMaps](#v1.projects.locations.environments.userWorkloadsConfigMaps)

- [REST Resource: v1.projects.locations.environments.userWorkloadsSecrets](#v1.projects.locations.environments.userWorkloadsSecrets)

- [REST Resource: v1.projects.locations.environments.workloads](#v1.projects.locations.environments.workloads)

- [REST Resource: v1.projects.locations.imageVersions](#v1.projects.locations.imageVersions)

- [REST Resource: v1.projects.locations.operations](#v1.projects.locations.operations)

## Service: composer.googleapis.com

To call this service, we recommend that you use the Google-provided [client libraries](https://berlin.devsitetest.how/apis/docs/client-libraries-explained). If your application needs to use your own libraries to call this service, use the following information when you make the API requests.

### Discovery document

A [Discovery Document](https://apis-berlin-build0.goog/discovery/v1/reference/apis) is a machine-readable specification for describing and consuming REST APIs. It is used to build client libraries, IDE plugins, and other tools that interact with Google APIs. One service may provide multiple discovery documents. This service provides the following discovery document:

- [https://composer.apis-berlin-build0.goog/$discovery/rest?version=v1](https://composer.apis-berlin-build0.goog/$discovery/rest?version=v1)

### Service endpoint

A [service endpoint](https://berlin.devsitetest.how/apis/design/glossary#api_service_endpoint) is a base URL that specifies the network address of an API service. One service might have multiple service endpoints. This service has the following service endpoint and all URIs below are relative to this service endpoint:

- `https://composer.apis-berlin-build0.goog`

## REST Resource: [v1.projects.locations.environments](/composer/docs/reference/rest/v1/projects.locations.environments)

| Methods | |
| --- | --- |
| `checkUpgrade` | The method `google.cloud.orchestration.airflow.service.v1.Environments.CheckUpgrade` is not available in Google Cloud Dedicated in Germany. |
| `create` | The method `google.cloud.orchestration.airflow.service.v1.Environments.CreateEnvironment` is not available in Google Cloud Dedicated in Germany. |
| `databaseFailover` | The method `google.cloud.orchestration.airflow.service.v1.Environments.DatabaseFailover` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.cloud.orchestration.airflow.service.v1.Environments.DeleteEnvironment` is not available in Google Cloud Dedicated in Germany. |
| `executeAirflowCommand` | The method `google.cloud.orchestration.airflow.service.v1.Environments.ExecuteAirflowCommand` is not available in Google Cloud Dedicated in Germany. |
| `fetchDatabaseProperties` | The method `google.cloud.orchestration.airflow.service.v1.Environments.FetchDatabaseProperties` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.cloud.orchestration.airflow.service.v1.Environments.GetEnvironment` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.cloud.orchestration.airflow.service.v1.Environments.ListEnvironments` is not available in Google Cloud Dedicated in Germany. |
| `loadSnapshot` | The method `google.cloud.orchestration.airflow.service.v1.Environments.LoadSnapshot` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.cloud.orchestration.airflow.service.v1.Environments.UpdateEnvironment` is not available in Google Cloud Dedicated in Germany. |
| `pollAirflowCommand` | The method `google.cloud.orchestration.airflow.service.v1.Environments.PollAirflowCommand` is not available in Google Cloud Dedicated in Germany. |
| `restartWebServer` | The method `google.cloud.orchestration.airflow.service.v1.Environments.RestartWebServer` is not available in Google Cloud Dedicated in Germany. |
| `saveSnapshot` | The method `google.cloud.orchestration.airflow.service.v1.Environments.SaveSnapshot` is not available in Google Cloud Dedicated in Germany. |
| `stopAirflowCommand` | The method `google.cloud.orchestration.airflow.service.v1.Environments.StopAirflowCommand` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects.locations.environments.userWorkloadsConfigMaps](/composer/docs/reference/rest/v1/projects.locations.environments.userWorkloadsConfigMaps)

| Methods | |
| --- | --- |
| `create` | The method `google.cloud.orchestration.airflow.service.v1.Environments.CreateUserWorkloadsConfigMap` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.cloud.orchestration.airflow.service.v1.Environments.DeleteUserWorkloadsConfigMap` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.cloud.orchestration.airflow.service.v1.Environments.GetUserWorkloadsConfigMap` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.cloud.orchestration.airflow.service.v1.Environments.ListUserWorkloadsConfigMaps` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `google.cloud.orchestration.airflow.service.v1.Environments.UpdateUserWorkloadsConfigMap` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects.locations.environments.userWorkloadsSecrets](/composer/docs/reference/rest/v1/projects.locations.environments.userWorkloadsSecrets)

| Methods | |
| --- | --- |
| `create` | The method `google.cloud.orchestration.airflow.service.v1.Environments.CreateUserWorkloadsSecret` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.cloud.orchestration.airflow.service.v1.Environments.DeleteUserWorkloadsSecret` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.cloud.orchestration.airflow.service.v1.Environments.GetUserWorkloadsSecret` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.cloud.orchestration.airflow.service.v1.Environments.ListUserWorkloadsSecrets` is not available in Google Cloud Dedicated in Germany. |
| `update` | The method `google.cloud.orchestration.airflow.service.v1.Environments.UpdateUserWorkloadsSecret` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects.locations.environments.workloads](/composer/docs/reference/rest/v1/projects.locations.environments.workloads)

| Methods | |
| --- | --- |
| `list` | The method `google.cloud.orchestration.airflow.service.v1.Environments.ListWorkloads` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects.locations.imageVersions](/composer/docs/reference/rest/v1/projects.locations.imageVersions)

| Methods | |
| --- | --- |
| `list` | The method `google.cloud.orchestration.airflow.service.v1.ImageVersions.ListImageVersions` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects.locations.operations](/composer/docs/reference/rest/v1/projects.locations.operations)

| Methods | |
| --- | --- |
| `delete` | `DELETE /v1/{name=projects/*/locations/*/operations/*}` Deletes a long-running operation. |
| `get` | `GET /v1/{name=projects/*/locations/*/operations/*}` Gets the latest state of a long-running operation. |
| `list` | `GET /v1/{name=projects/*/locations/*}/operations` Lists operations that match the specified filter in the request. |