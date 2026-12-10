# Essential Contacts API

Source: https://berlin.devsitetest.how/resource-manager/docs/reference/essentialcontacts/rest
Last updated: 2025-09-25

- [REST Resource: v1beta1.folders.contacts](#v1beta1.folders.contacts)

- [REST Resource: v1beta1.organizations.contacts](#v1beta1.organizations.contacts)

- [REST Resource: v1beta1.projects.contacts](#v1beta1.projects.contacts)

- [REST Resource: v1.folders.contacts](#v1.folders.contacts)

- [REST Resource: v1.organizations.contacts](#v1.organizations.contacts)

- [REST Resource: v1.projects.contacts](#v1.projects.contacts)

## Service: essentialcontacts.googleapis.com

### Discovery document

A [Discovery Document](https://apis-berlin-build0.goog/discovery/v1/reference/apis) is a machine-readable specification for describing and consuming REST APIs. It is used to build client libraries, IDE plugins, and other tools that interact with Google APIs. One service may provide multiple discovery documents. This service provides the following discovery documents:

- [https://essentialcontacts.apis-berlin-build0.goog/$discovery/rest?version=v1](https://essentialcontacts.apis-berlin-build0.goog/$discovery/rest?version=v1)

- [https://essentialcontacts.apis-berlin-build0.goog/$discovery/rest?version=v1beta1](https://essentialcontacts.apis-berlin-build0.goog/$discovery/rest?version=v1beta1)

### Service endpoint

A [service endpoint](https://berlin.devsitetest.how/apis/design/glossary#api_service_endpoint) is a base URL that specifies the network address of an API service. One service might have multiple service endpoints. This service has the following service endpoint and all URIs below are relative to this service endpoint:

- `https://essentialcontacts.apis-berlin-build0.goog`

## REST Resource: [v1beta1.folders.contacts](/resource-manager/docs/reference/essentialcontacts/rest/v1beta1/folders.contacts)

| Methods | |
| --- | --- |
| `compute` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.ComputeContacts` is not available in Google Cloud Dedicated in Germany. |
| `create` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.CreateContact` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.DeleteContact` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.GetContact` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.ListContacts` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.UpdateContact` is not available in Google Cloud Dedicated in Germany. |
| `sendTestMessage` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.SendTestMessage` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1beta1.organizations.contacts](/resource-manager/docs/reference/essentialcontacts/rest/v1beta1/organizations.contacts)

| Methods | |
| --- | --- |
| `compute` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.ComputeContacts` is not available in Google Cloud Dedicated in Germany. |
| `create` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.CreateContact` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.DeleteContact` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.GetContact` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.ListContacts` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.UpdateContact` is not available in Google Cloud Dedicated in Germany. |
| `sendTestMessage` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.SendTestMessage` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1beta1.projects.contacts](/resource-manager/docs/reference/essentialcontacts/rest/v1beta1/projects.contacts)

| Methods | |
| --- | --- |
| `compute` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.ComputeContacts` is not available in Google Cloud Dedicated in Germany. |
| `create` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.CreateContact` is not available in Google Cloud Dedicated in Germany. |
| `delete` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.DeleteContact` is not available in Google Cloud Dedicated in Germany. |
| `get` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.GetContact` is not available in Google Cloud Dedicated in Germany. |
| `list` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.ListContacts` is not available in Google Cloud Dedicated in Germany. |
| `patch` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.UpdateContact` is not available in Google Cloud Dedicated in Germany. |
| `sendTestMessage` | The method `google.cloud.essentialcontacts.v1beta1.EssentialContactsService.SendTestMessage` is not available in Google Cloud Dedicated in Germany. |

## REST Resource: [v1.folders.contacts](/resource-manager/docs/reference/essentialcontacts/rest/v1/folders.contacts)

| Methods | |
| --- | --- |
| `compute` | `GET /v1/{parent=folders/*}/contacts:compute` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Lists all contacts for the resource that are subscribed to the specified notification categories, including contacts inherited from any parent resources. |
| `create` | `POST /v1/{parent=folders/*}/contacts` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Adds a new contact for a resource. |
| `delete` | `DELETE /v1/{name=folders/*/contacts/*}` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Deletes a contact. |
| `get` | `GET /v1/{name=folders/*/contacts/*}` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Gets a single contact. |
| `list` | `GET /v1/{parent=folders/*}/contacts` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Lists the contacts that have been set on a resource. |
| `patch` | `PATCH /v1/{contact.name=folders/*/contacts/*}` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Updates a contact. |
| `sendTestMessage` | `POST /v1/{resource=folders/*}/contacts:sendTestMessage` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Allows a contact admin to send a test message to contact to verify that it has been configured correctly. |

## REST Resource: [v1.organizations.contacts](/resource-manager/docs/reference/essentialcontacts/rest/v1/organizations.contacts)

| Methods | |
| --- | --- |
| `compute` | `GET /v1/{parent=organizations/*}/contacts:compute` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Lists all contacts for the resource that are subscribed to the specified notification categories, including contacts inherited from any parent resources. |
| `create` | `POST /v1/{parent=organizations/*}/contacts` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Adds a new contact for a resource. |
| `delete` | `DELETE /v1/{name=organizations/*/contacts/*}` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Deletes a contact. |
| `get` | `GET /v1/{name=organizations/*/contacts/*}` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Gets a single contact. |
| `list` | `GET /v1/{parent=organizations/*}/contacts` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Lists the contacts that have been set on a resource. |
| `patch` | `PATCH /v1/{contact.name=organizations/*/contacts/*}` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Updates a contact. |
| `sendTestMessage` | `POST /v1/{resource=organizations/*}/contacts:sendTestMessage` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Allows a contact admin to send a test message to contact to verify that it has been configured correctly. |

## REST Resource: [v1.projects.contacts](/resource-manager/docs/reference/essentialcontacts/rest/v1/projects.contacts)

| Methods | |
| --- | --- |
| `compute` | `GET /v1/{parent=projects/*}/contacts:compute` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Lists all contacts for the resource that are subscribed to the specified notification categories, including contacts inherited from any parent resources. |
| `create` | `POST /v1/{parent=projects/*}/contacts` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Adds a new contact for a resource. |
| `delete` | `DELETE /v1/{name=projects/*/contacts/*}` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Deletes a contact. |
| `get` | `GET /v1/{name=projects/*/contacts/*}` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Gets a single contact. |
| `list` | `GET /v1/{parent=projects/*}/contacts` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Lists the contacts that have been set on a resource. |
| `patch` | `PATCH /v1/{contact.name=projects/*/contacts/*}` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Updates a contact. |
| `sendTestMessage` | `POST /v1/{resource=projects/*}/contacts:sendTestMessage` IAM fallback, Billing Admin fallback, and TECHNICAL_INCIDENTS category are not supported. Allows a contact admin to send a test message to contact to verify that it has been configured correctly. |