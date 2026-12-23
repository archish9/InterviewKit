# Interview prep manifest

## Run header

| Field | Value |
| --- | --- |
| subject | Kafka consumer groups |
| role | Backend / data platform engineer (assumed, see note) |
| seniority | mid-to-senior (assumed) |
| stack | Apache Kafka, Java/any client |
| jd path | |
| mode | build |
| output path | kafka-consumer-groups.md |
| cv path | |

## Sources

| URL | Status | Date | Batch |
| --- | --- | --- | --- |
| https://kafka.apache.org/44/operations/consumer-rebalance-protocol/ | fetched | 2026-12-18 | 1 |
| https://kafka.apache.org/40/configuration/consumer-configs/ | fetched | 2026-12-18 | 1 |
| https://docs.confluent.io/platform/8.4/clients/consumer.html | fetched | 2026-12-18 | 1 |
| https://docs.confluent.io/kafka/introduction.html | fetched | 2026-12-18 | 1 |
| https://cwiki.apache.org/confluence/display/KAFKA/KIP-848:+The+Next+Generation+of+the+Consumer+Rebalance+Protocol | pending | 2026-12-18 | |
| https://docs.confluent.io/kafka/design/delivery-semantics.html | pending | 2026-12-18 | |

## Questions

| Anchor | Question | Batch | Word count | Origin | Split from |
| --- | --- | --- | --- | --- | --- |
| topic-what-are-a-kafka-topic-and-a-partition | What are a Kafka topic and a partition? | 1 | 331 | gap-fill | |
| topic-what-is-an-offset-and-who-keeps-track-of-it | What is an offset, and who keeps track of it? | 1 | 293 | gap-fill | |
| topic-what-is-a-consumer-group-and-why-would-i-use-one | What is a consumer group, and why would I use one? | 1 | 282 | seed | |
| topic-what-does-the-group-coordinator-do-and-what-are-heartbeats-for | What does the group coordinator do, and what are heartbeats for? | 1 | 267 | seed | |
| topic-how-does-kafka-decide-which-consumer-reads-which-partition | How does Kafka decide which consumer reads which partition? | 1 | 256 | seed | |
| topic-what-is-the-poll-loop-and-why-does-a-slow-loop-get-a-consumer-kicked-out | What is the poll loop, and why does a slow loop get a consumer kicked out? | 1 | 301 | seed | |
| topic-what-is-a-rebalance-and-what-triggers-one | What is a rebalance, and what triggers one? | 1 | 264 | seed | |
| topic-why-can-a-rebalance-stop-the-whole-group-and-how-does-cooperative-rebalancing-help | Why can a rebalance stop the whole group, and how does cooperative rebalancing help? | 1 | 257 | seed | |
| topic-what-is-static-membership-and-when-is-it-worth-using | What is static membership, and when is it worth using? | 1 | 282 | seed | |
| topic-what-is-the-new-consumer-rebalance-protocol-and-how-do-i-turn-it-on | What is the new consumer rebalance protocol, and how do I turn it on? | 1 | 275 | seed | |

## Terms

| Term | Taught at | First used at |
| --- | --- | --- |
| topic | topic-what-are-a-kafka-topic-and-a-partition | topic-what-are-a-kafka-topic-and-a-partition |
| partition | topic-what-are-a-kafka-topic-and-a-partition | topic-what-are-a-kafka-topic-and-a-partition |
| broker | topic-what-are-a-kafka-topic-and-a-partition | topic-what-are-a-kafka-topic-and-a-partition |
| offset | topic-what-is-an-offset-and-who-keeps-track-of-it | topic-what-is-an-offset-and-who-keeps-track-of-it |
| committed offset | topic-what-is-an-offset-and-who-keeps-track-of-it | topic-what-is-an-offset-and-who-keeps-track-of-it |
| consumer group | topic-what-is-a-consumer-group-and-why-would-i-use-one | topic-what-is-a-consumer-group-and-why-would-i-use-one |
| group coordinator | topic-what-does-the-group-coordinator-do-and-what-are-heartbeats-for | topic-what-does-the-group-coordinator-do-and-what-are-heartbeats-for |
| heartbeat | topic-what-does-the-group-coordinator-do-and-what-are-heartbeats-for | topic-what-does-the-group-coordinator-do-and-what-are-heartbeats-for |
| session timeout | topic-what-does-the-group-coordinator-do-and-what-are-heartbeats-for | topic-what-does-the-group-coordinator-do-and-what-are-heartbeats-for |
| assignor | topic-how-does-kafka-decide-which-consumer-reads-which-partition | topic-how-does-kafka-decide-which-consumer-reads-which-partition |
| poll loop | topic-what-is-the-poll-loop-and-why-does-a-slow-loop-get-a-consumer-kicked-out | topic-what-is-the-poll-loop-and-why-does-a-slow-loop-get-a-consumer-kicked-out |
| rebalance | topic-what-is-a-rebalance-and-what-triggers-one | topic-what-does-the-group-coordinator-do-and-what-are-heartbeats-for |
| revoke | topic-why-can-a-rebalance-stop-the-whole-group-and-how-does-cooperative-rebalancing-help | topic-why-can-a-rebalance-stop-the-whole-group-and-how-does-cooperative-rebalancing-help |
| static member | topic-what-is-static-membership-and-when-is-it-worth-using | topic-what-is-static-membership-and-when-is-it-worth-using |

## Batches

| Number | Scope | Status | Date | Resume position |
| --- | --- | --- | --- | --- |
| 0 | plan | approved | 2026-12-18 | |
| 1 | Part B Foundations + Part C Rebalancing: sources 1-3 (+ intro page added as gap-fill source) | awaiting approval | 2026-12-18 | after topic-what-is-the-new-consumer-rebalance-protocol-and-how-do-i-turn-it-on, 10 of 12 entries |
| 2 | Part C Rebalancing (KIP-848) + Part D Offsets and delivery: sources 4-5 | planned | 2026-12-18 | |

## Open items

- Unverified: whether a second consumer group on the same topic reads every record independently; no fetched page stated it, so it is left out of the guide. Batch 2 should source it.
- Unverified: the rebalance entry says the older protocol had a global synchronisation barrier; inferred from the Kafka docs saying the new protocol removes one. KIP-848 (batch 2) should confirm.
- Skipped on purpose: JoinGroup/SyncGroup mechanics of the classic protocol, because no page read this run covers them. Source it in batch 2 if wanted.
- Skipped on purpose: offset commit mechanics, auto.offset.reset and delivery guarantees, deferred to Part D in batch 2.
- Terms deferred to batch 2: commit (sync vs async), at-least-once, auto.offset.reset, lag.
