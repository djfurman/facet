---
number: "0018"
title: Use commercial AWS and leave GovCloud to the customer
status: Accepted
date: 2026-12-20
accepted_by: djfurman
supersedes: []
---

# 0018: Use commercial AWS and leave GovCloud to the customer

## Context

FACET needs AWS environments for building, testing and rehearsing releases.
Government customers are expected to run production in AWS GovCloud (US) and to
want control of that environment themselves.

## Decision

- The project manages three environments, all in commercial AWS:
  - **support:** shared services such as the container registry
  - **qa:** testing of candidate releases
  - **prod-mirror:** a rehearsal of the customer's production setup
- The customer owns and operates any GovCloud environment. The project does not
  manage resources or hold credentials there.
- Every project-managed environment is defined in OpenTofu under
  `infra/<environment>/`. The support environment, including all ECR setup, is
  in `infra/support/`.

## Alternatives

- **Run everything in GovCloud:** closest to production, but puts the project
  inside an environment the customer is expected to control.
- **Manage the customer's GovCloud environment for them:** simpler handoff, but
  brings their access and compliance obligations onto the project.

## Consequences

- The project can build and test without access to a customer environment.
- Responsibility changes hands at a clear point: the published container images.
- ECR cannot replicate images from commercial AWS to GovCloud, so delivery needs
  a separate copy step. Its design is still open.
- prod-mirror cannot be an exact copy. Differences in GovCloud services,
  endpoints and ARNs must be handled in configuration and tested by the customer.
- Only non-production data belongs in these environments.

## Evidence

- AWS, [GovCloud compared to standard Regions][govcloud]: GovCloud Regions are
  physically isolated, logically network-isolated from other Regions, and use
  separate authentication.
- AWS, [ECR private image replication][replication]: "Cross-Region replication
  is not supported between AWS partitions."
- **Assumption:** customers will want to control their own GovCloud environment.
  No customer has confirmed this yet. Revisit this ADR if one asks otherwise.

[govcloud]: https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-differences.html
[replication]: https://docs.aws.amazon.com/AmazonECR/latest/userguide/replication.html
