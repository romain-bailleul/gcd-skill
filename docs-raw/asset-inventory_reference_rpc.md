# Cloud Asset API

Source: https://berlin.devsitetest.how/asset-inventory/docs/reference/rpc
Last updated: 2026-04-24

The Cloud Asset API manages the history and inventory of Google Cloud Dedicated resources.

## Service: cloudasset.googleapis.com

The Service name `cloudasset.googleapis.com` is needed to create RPC client stubs.

## `google.cloud.asset.v1.AssetService`

| Methods | |
| --- | --- |
| `BatchGetAssetsHistory` | Batch gets the update history of assets that overlap a time window. |
| `ExportAssets` | Exports assets with time and resource types to a given Cloud Storage location/BigQuery table. |
| `ListAssets` | Lists assets with time and resource types and returns paged results in response. |
| `SearchAllIamPolicies` | Searches all IAM policies within the specified scope, such as a project, folder, or organization. |
| `SearchAllResources` | Searches all Google Cloud Dedicated resources within the specified scope, such as a project, folder, or organization. |

## `google.longrunning.Operations`

| Methods | |
| --- | --- |
| `CancelOperation` | Starts asynchronous cancellation on a long-running operation. |
| `DeleteOperation` | Deletes a long-running operation. |
| `GetOperation` | Gets the latest state of a long-running operation. |
| `ListOperations` | Lists operations that match the specified filter in the request. |
| `WaitOperation` | The method `google.longrunning.Operations.WaitOperation` is not available in Google Cloud Dedicated in Germany. |