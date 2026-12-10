# NCC in Cloud de Confiance versus Google Cloud

Source: https://documentation.s3ns.fr/network-connectivity/docs/network-connectivity-center/tpc-differences
Last updated: 2026-12-10

Network Connectivity Center (NCC) is a centralized management service that simplifies
how large-scale networks connect. It uses a hub-and-spoke architecture to
connect multiple Virtual Private Cloud (VPC) networks, on-premises data centers,
and branch offices.
This page describes the differences between the
Cloud de Confiance and Google Cloud versions of NCC.

For more detailed information about NCC, see the
[NCC overview](/network-connectivity/docs/network-connectivity-center/concepts/overview) and the rest of the
NCC documentation.

## Key differences

There are some differences between the Cloud de Confiance version of NCC and
the Google Cloud version.
Some notable differences include the following:

- Only VPC spokes and hybrid spokes are available.

- NCC Gateway spokes are unavailable.

- Producer VPC spokes are unavailable.

- Support for global Google APIs for Private Service Connect endpoint propagation through NCC is unavailable.

A more detailed list of differences is provided in the rest of this section.
If you are already familiar with Google Cloud, we recommend that you review these
differences carefully, particularly before designing an application to run on
Cloud de Confiance. We also recommend reviewing the [general differences between Cloud de Confiance and Google Cloud](/docs/overview/tpc-key-differences).

If you would like to use a particular NCC feature that isn't currently
available in Cloud de Confiance, contact
[Cloud de Confiance support](https://support.s3ns.fr).
To be notified when new features roll out in Cloud de Confiance, subscribe to the
[release notes](/release-notes). Unless otherwise specified, features that are in preview are not available in
Cloud de Confiance.

### Network

| | |
| --- | --- |
| **NCC Gateway spokes** | NCC Gateway spokes are unavailable in Trusted Cloud |
| **Producer VPC spokes** | Producer VPC spokes are unavailable in Trusted Cloud. |
| **Global Private Service Connect endpoint propagation** | Support for global Private Service Connect endpoint propagation through NCC is unavailable in Trusted Cloud. |

## Related guides

The following information might also affect how you use and design for NCC
in Cloud de Confiance by S3NS. These guides include general information about working in Cloud de Confiance,
including documentation, security and access control, billing, tooling, and service usage.

For details about other services and features in Cloud de Confiance and their differences from
their Google Cloud counterparts, see the [product list.](https://documentation.s3ns.fr/products)

### Related products

- [Virtual Private Cloud in Cloud de Confiance by S3NS](/vpc/docs/tpc-differences)

### Cloud de Confiance guides

- [Cloud de Confiance by S3NS overview](/docs/overview/tpc-overview)

- [Key differences between Cloud de Confiance by S3NS and Google Cloud](/docs/overview/tpc-key-differences)