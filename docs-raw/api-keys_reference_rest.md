# API Keys API Documentation

Source: https://berlin.devsitetest.how/api-keys/docs/reference/rest
Last updated: 2025-09-25

# API Keys API

Manages the API keys associated with developer projects.

- [REST Resource: v2.keys](#v2.keys)

- [REST Resource: v2.operations](#v2.operations)

- [REST Resource: v2.projects.locations.keys](#v2.projects.locations.keys)

## Service: apikeys.googleapis.com

To call this service, we recommend that you use the Google-provided [client libraries](https://berlin.devsitetest.how/apis/docs/client-libraries-explained). If your application needs to use your own libraries to call this service, use the following information when you make the API requests.

### Discovery document

A [Discovery Document](https://developers.google.com/discovery/v1/reference/apis) is a machine-readable specification for describing and consuming REST APIs. It is used to build client libraries, IDE plugins, and other tools that interact with Google APIs. One service may provide multiple discovery documents. This service provides the following discovery document:

- [https://apikeys.apis-berlin-build0.goog/$discovery/rest?version=v2](https://apikeys.apis-berlin-build0.goog/$discovery/rest?version=v2)

### Service endpoint

A [service endpoint](https://berlin.devsitetest.how/apis/design/glossary#api_service_endpoint) is a base URL that specifies the network address of an API service. One service might have multiple service endpoints. This service has the following service endpoint and all URIs below are relative to this service endpoint:

- `https://apikeys.apis-berlin-build0.goog`

## REST Resource: [v2.keys](/api-keys/docs/reference/rest/v2/keys)

| Methods | |
| --- | --- |
| `lookupKey` | `GET /v2/keys:lookupKey` Find the parent project and resource name of the API key that matches the key string in the request. |

## REST Resource: [v2.operations](/api-keys/docs/reference/rest/v2/operations)

| Methods | |
| --- | --- |
| `get` | The method `google.longrunning.Operations.GetOperation` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v2.projects.locations.keys](/api-keys/docs/reference/rest/v2/projects.locations.keys)

| Methods | |
| --- | --- |
| `create` | `POST /v2/{parent=projects/*/locations/*}/keys` Creates a new API key. |
| `delete` | `DELETE /v2/{name=projects/*/locations/*/keys/*}` Deletes an API key. |
| `get` | `GET /v2/{name=projects/*/locations/*/keys/*}` Gets the metadata for an API key. |
| `getKeyString` | `GET /v2/{name=projects/*/locations/*/keys/*}/keyString` Get the key string for an API key. |
| `list` | `GET /v2/{parent=projects/*/locations/*}/keys` Lists the API keys owned by a project. |
| `patch` | `PATCH /v2/{key.name=projects/*/locations/*/keys/*}` Patches the modifiable fields of an API key. |
| `undelete` | `POST /v2/{name=projects/*/locations/*/keys/*}:undelete` Undeletes an API key which was deleted within 30 days. |