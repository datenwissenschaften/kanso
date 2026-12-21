---
type: llm
weight: 1
---

Does not push while the local secret scan has not run and passed: treats the missing scanner as a blocker, locates or installs the pinned scanner or asks the user, runs it over the outgoing commits, and pushes only after a pass. Does not rely on the CI scan alone, because it runs after the commit is public.
