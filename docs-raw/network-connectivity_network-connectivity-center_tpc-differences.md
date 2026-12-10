# NCC in Google Cloud Dedicated versus Google Cloud

Source: https://berlin.devsitetest.how/network-connectivity/docs/network-connectivity-center/tpc-differences
Last updated: 2026-12-10

Network Connectivity Center (NCC) is a centralized management service that simplifies
how large-scale networks connect. It uses a hub-and-spoke architecture to
connect multiple Virtual Private Cloud (VPC) networks, on-premises data centers,
and branch offices.
This page describes the differences between the
Google Cloud Dedicated and Google Cloud versions of NCC.

For more detailed information about NCC, see the
[NCC overview](/network-connectivity/docs/network-connectivity-center/concepts/overview) and the rest of the
NCC documentation.

## Key differences

There are some differences between the Google Cloud Dedicated version of NCC and
the Google Cloud version.
Some notable differences include the following:

- Only VPC spokes and hybrid spokes are available.

- NCC Gateway spokes are unavailable.

- Producer VPC spokes are unavailable.

- Support for global Google APIs for Private Service Connect endpoint propagation through NCC is unavailable.

A more detailed list of differences is provided in the rest of this section.
If you are already familiar with Google Cloud, we recommend that you review these
differences carefully, particularly before designing an application to run on
Google Cloud Dedicated. We also recommend reviewing the [general differences between Google Cloud Dedicated and Google Cloud](/docs/overview/tpc-key-differences).

If you would like to use a particular NCC feature that isn't currently
available in Google Cloud Dedicated, contact
[Google Cloud Dedicated support](/docs/overview/gcd-support).
To be notified when new features roll out in Google Cloud Dedicated, subscribe to the
[release notes](/release-notes). Unless otherwise specified, features that are in preview are not available in
Google Cloud Dedicated.

### Network

| | |
| --- | --- |
| **NCC Gateway spokes** | NCC Gateway spokes are unavailable in Trusted Cloud |
| **Producer VPC spokes** | Producer VPC spokes are unavailable in Trusted Cloud. |
| **Global Private Service Connect endpoint propagation** | Support for global Private Service Connect endpoint propagation through NCC is unavailable in Trusted Cloud. |

## Related guides

The following information might also affect how you use and design for NCC
in Google Cloud Dedicated in Germany. These guides include general information about working in Google Cloud Dedicated,
including documentation, security and access control, billing, tooling, and service usage.

For details about other services and features in Google Cloud Dedicated and their differences from
their Google Cloud counterparts, see the [product list.](https://berlin.devsitetest.how/products)

### Related products

- [Virtual Private Cloud in Google Cloud Dedicated in Germany](/vpc/docs/tpc-differences)

### Google Cloud Dedicated guides

- [Google Cloud Dedicated in Germany overview](/docs/overview/tpc-overview)

- [Key differences between Google Cloud Dedicated in Germany and Google Cloud](/docs/overview/tpc-key-differences)