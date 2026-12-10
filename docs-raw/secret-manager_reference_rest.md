# Secret Manager API

Source: https://berlin.devsitetest.how/secret-manager/docs/reference/rest
Last updated: 2026-11-12

Stores sensitive data such as API keys, passwords, and certificates. Provides convenience while improving security.

- [REST Resource: v1.projects.locations](#v1.projects.locations)

- [REST Resource: v1.projects.locations.secrets](#v1.projects.locations.secrets)

- [REST Resource: v1.projects.locations.secrets.versions](#v1.projects.locations.secrets.versions)

- [REST Resource: v1.projects.secrets](#v1.projects.secrets)

- [REST Resource: v1.projects.secrets.versions](#v1.projects.secrets.versions)

## Service: secretmanager.googleapis.com

To call this service, we recommend that you use the Google-provided [client libraries](https://berlin.devsitetest.how/apis/docs/client-libraries-explained). If your application needs to use your own libraries to call this service, use the following information when you make the API requests.

### Discovery document

A [Discovery Document](https://apis-berlin-build0.goog/discovery/v1/reference/apis) is a machine-readable specification for describing and consuming REST APIs. It is used to build client libraries, IDE plugins, and other tools that interact with Google APIs. One service may provide multiple discovery documents. This service provides the following discovery document:

- [https://secretmanager.apis-berlin-build0.goog/$discovery/rest?version=v1](https://secretmanager.apis-berlin-build0.goog/$discovery/rest?version=v1)

### Service endpoint

A [service endpoint](https://berlin.devsitetest.how/apis/design/glossary#api_service_endpoint) is a base URL that specifies the network address of an API service. One service might have multiple service endpoints. This service has the following service endpoint and all URIs below are relative to this service endpoint:

- `https://secretmanager.apis-berlin-build0.goog`

### Regional service endpoint

A regional service endpoint is a base URL that specifies the network address of an API service in a single region. A service that is available in multiple regions might have multiple regional endpoints. Select a location to see its regional service endpoint for this service.

- `https://secretmanager.apis-berlin-build0.goog`

## REST Resource: [v1.projects.locations](/secret-manager/docs/reference/rest/v1/projects.locations)

| Methods | |
| --- | --- |
| `get` | `GET /v1/{name=projects/*/locations/*}` Gets information about a location. |
| `list` | `GET /v1/{name=projects/*}/locations` Lists information about the supported locations for this service. |

## REST Resource: [v1.projects.locations.secrets](/secret-manager/docs/reference/rest/v1/projects.locations.secrets)

| Methods | |
| --- | --- |
| `addVersion` | `POST /v1/{parent=projects/*/locations/*/secrets/*}:addVersion` Creates a new `SecretVersion` containing secret data and attaches it to an existing `Secret`. |
| `create` | `POST /v1/{parent=projects/*/locations/*}/secrets` Creates a new `Secret` containing no `SecretVersions`. |
| `delete` | `DELETE /v1/{name=projects/*/locations/*/secrets/*}` Deletes a `Secret`. |
| `get` | `GET /v1/{name=projects/*/locations/*/secrets/*}` Gets metadata for a given `Secret`. |
| `getIamPolicy` | `GET /v1/{resource=projects/*/locations/*/secrets/*}:getIamPolicy` Gets the access control policy for a secret. |
| `list` | `GET /v1/{parent=projects/*/locations/*}/secrets` Lists `Secrets`. |
| `patch` | `PATCH /v1/{secret.name=projects/*/locations/*/secrets/*}` Updates metadata of an existing `Secret`. |
| `setIamPolicy` | `POST /v1/{resource=projects/*/locations/*/secrets/*}:setIamPolicy` Sets the access control policy on the specified secret. |
| `testIamPermissions` | `POST /v1/{resource=projects/*/locations/*/secrets/*}:testIamPermissions` Returns permissions that a caller has for the specified secret. |
| `enableManagedRotation` | The method `google.cloud.secretmanager.v1.SecretManagerService.EnableManagedRotation` is not available in Google Cloud Dedicated in Germany. |
| `rotateSecret` | The method `google.cloud.secretmanager.v1.SecretManagerService.RotateSecret` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects.locations.secrets.versions](/secret-manager/docs/reference/rest/v1/projects.locations.secrets.versions)

| Methods | |
| --- | --- |
| `access` | `GET /v1/{name=projects/*/locations/*/secrets/*/versions/*}:access` Accesses a `SecretVersion`. |
| `destroy` | `POST /v1/{name=projects/*/locations/*/secrets/*/versions/*}:destroy` Destroys a `SecretVersion`. |
| `disable` | `POST /v1/{name=projects/*/locations/*/secrets/*/versions/*}:disable` Disables a `SecretVersion`. |
| `enable` | `POST /v1/{name=projects/*/locations/*/secrets/*/versions/*}:enable` Enables a `SecretVersion`. |
| `get` | `GET /v1/{name=projects/*/locations/*/secrets/*/versions/*}` Gets metadata for a `SecretVersion`. |
| `list` | `GET /v1/{parent=projects/*/locations/*/secrets/*}/versions` Lists `SecretVersions`. |

## REST Resource: [v1.projects.secrets](/secret-manager/docs/reference/rest/v1/projects.secrets)

| Methods | |
| --- | --- |
| `addVersion` | `POST /v1/{parent=projects/*/secrets/*}:addVersion` Creates a new `SecretVersion` containing secret data and attaches it to an existing `Secret`. |
| `create` | `POST /v1/{parent=projects/*}/secrets` Creates a new `Secret` containing no `SecretVersions`. |
| `delete` | `DELETE /v1/{name=projects/*/secrets/*}` Deletes a `Secret`. |
| `get` | `GET /v1/{name=projects/*/secrets/*}` Gets metadata for a given `Secret`. |
| `getIamPolicy` | `GET /v1/{resource=projects/*/secrets/*}:getIamPolicy` Gets the access control policy for a secret. |
| `list` | `GET /v1/{parent=projects/*}/secrets` Lists `Secrets`. |
| `patch` | `PATCH /v1/{secret.name=projects/*/secrets/*}` Updates metadata of an existing `Secret`. |
| `setIamPolicy` | `POST /v1/{resource=projects/*/secrets/*}:setIamPolicy` Sets the access control policy on the specified secret. |
| `testIamPermissions` | `POST /v1/{resource=projects/*/secrets/*}:testIamPermissions` Returns permissions that a caller has for the specified secret. |
| `enableManagedRotation` | The method `google.cloud.secretmanager.v1.SecretManagerService.EnableManagedRotation` is not available in Google Cloud Dedicated in Germany. |
| `rotateSecret` | The method `google.cloud.secretmanager.v1.SecretManagerService.RotateSecret` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.projects.secrets.versions](/secret-manager/docs/reference/rest/v1/projects.secrets.versions)

| Methods | |
| --- | --- |
| `access` | `GET /v1/{name=projects/*/secrets/*/versions/*}:access` Accesses a `SecretVersion`. |
| `destroy` | `POST /v1/{name=projects/*/secrets/*/versions/*}:destroy` Destroys a `SecretVersion`. |
| `disable` | `POST /v1/{name=projects/*/secrets/*/versions/*}:disable` Disables a `SecretVersion`. |
| `enable` | `POST /v1/{name=projects/*/secrets/*/versions/*}:enable` Enables a `SecretVersion`. |
| `get` | `GET /v1/{name=projects/*/secrets/*/versions/*}` Gets metadata for a `SecretVersion`. |
| `list` | `GET /v1/{parent=projects/*/secrets/*}/versions` Lists `SecretVersions`. |