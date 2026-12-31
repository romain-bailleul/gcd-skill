# Quotas and limits

Source: https://documentation.s3ns.fr/api-keys/docs/quotas
Last updated: 2026-12-30

The API Keys API uses quotas and system limits to help maintain fairness and
reduce spikes in resource use. Quotas and system limits restrict how much of a
resource your Cloud de Confiance by S3NS projects, folders, and organizations can use.

*Quotas* have default values, but you can typically request
adjustments. *System limits* are fixed values that can't be changed.

In most cases, if you try to use more of a resource than its quota or system
limit allows, the system blocks access, and your task fails.

For more information about quotas and system limits, see the
[Cloud Quotas overview](/docs/quotas/overview).

## Rate quotas

Calls to API Keys are subject to the following quotas:

| API call type | Limit |
| --- | --- |
| Read-only calls | 240 API calls per minute. |
| Write calls | 120 API calls per minute. |

To request an increase to these quotas:

- In the Cloud de Confiance console, go to the **IAM & admin** > **Quotas** page. [Go to Quotas](https://console.cloud.s3nscloud.fr/iam-admin/quotas)

- Select the **API Keys API** quota that you want to increase: **Read requests per minute** and/or **Write requests per minute**.

- Click add **Edit Quotas**.

- Fill out the form on the right side.

- Click **Submit request**.