> **About this example.** This is the real output of a real run of InterviewKit on 2026-12-18, made when the skill was still called `interview-prep`. The subject was Kafka consumer groups.
>
> **It is batch 1 of a planned 2, so it is deliberately incomplete.** The run stopped between batches to ask for approval, and that stop is what you see here: ten entries now, with the offsets and delivery topics left for batch 2. The companion file `kafka-consumer-groups.manifest.md` records what is done, what is pending, and where to resume.
>
> **The guide below is the run's output, unedited.** Nothing under the title was changed after the run. The conformance checker gives two results, depending on how you run it. On the guide alone it reports 10 entries, 0 violations, 0 warnings. On the guide together with its manifest it reports 10 entries, 0 violations, 3 warnings. The three warnings are forward references to the term "rebalance", each linked to the entry that teaches it. The skill's `gap-fill.md` reference permits that, so a warning here is not a failure. The manifest's Terms table is what lets the checker run that check, which is why the warnings appear only when you supply it.
>
> **Four numbers were spot-checked against the raw pages:** `session.timeout.ms` defaults to 45000, `max.poll.records` defaults to 500, a replication factor of 3, and `group.max.size` of 2147483647.
>
> **The manifest was repaired, and only the manifest.** Its Run header predates a field the skill later renamed. Three repairs were made: the row `resume path` became `cv path`; that row's value was blanked, because the run had no resume and the old value pointed at the manifest itself; and the `output path` value was replaced with the generic `kafka-consumer-groups.md`, because the original named a scratch directory. The unrepaired originals are kept outside this repository.

---

# Kafka consumer groups: an interview guide for beginners

<!-- INDEX:START -->
- [What are a Kafka topic and a partition?](#topic-what-are-a-kafka-topic-and-a-partition)
- [What is an offset, and who keeps track of it?](#topic-what-is-an-offset-and-who-keeps-track-of-it)
- [What is a consumer group, and why would I use one?](#topic-what-is-a-consumer-group-and-why-would-i-use-one)
- [What does the group coordinator do, and what are heartbeats for?](#topic-what-does-the-group-coordinator-do-and-what-are-heartbeats-for)
- [How does Kafka decide which consumer reads which partition?](#topic-how-does-kafka-decide-which-consumer-reads-which-partition)
- [What is the poll loop, and why does a slow loop get a consumer kicked out?](#topic-what-is-the-poll-loop-and-why-does-a-slow-loop-get-a-consumer-kicked-out)
- [What is a rebalance, and what triggers one?](#topic-what-is-a-rebalance-and-what-triggers-one)
- [Why can a rebalance stop the whole group, and how does cooperative rebalancing help?](#topic-why-can-a-rebalance-stop-the-whole-group-and-how-does-cooperative-rebalancing-help)
- [What is static membership, and when is it worth using?](#topic-what-is-static-membership-and-when-is-it-worth-using)
- [What is the new consumer rebalance protocol, and how do I turn it on?](#topic-what-is-the-new-consumer-rebalance-protocol-and-how-do-i-turn-it-on)
<!-- INDEX:END -->

## Part B: Foundations

<a id="topic-what-are-a-kafka-topic-and-a-partition"></a>

### Q. What are a Kafka topic and a partition?

**In plain words.** A topic is a named logbook where events are only ever added at the bottom and never edited. Each line in it is a record. Because one logbook can get too big or too busy for one machine, Kafka splits it into several smaller logbooks called partitions, and the machines that hold them are called brokers. A producer is any program that writes records into a topic.

**How it works.** Kafka's own introduction describes a topic as an ordered, durable log of records, and says a topic is broken into partitions that live on different brokers ([Introduction to Apache Kafka](https://docs.confluent.io/kafka/introduction.html)). The producer chooses which partition each record goes to. It can spread records evenly, or it can use the record's key: records with the same key, such as the same customer identifier, go to the same partition.

Suppose a topic called `orders` has three partitions and the key is the customer ID. Every order from customer 17 lands in the same partition, one after another, in the order written. Orders from customer 18 may land in a different partition, and nothing says whether customer 18's order happened before customer 17's.

**Why it matters in practice.** The ordering guarantee is only inside one partition: the introduction states Kafka orders events within a partition, not across the whole topic. The trap is designing as if the whole topic were one queue. If two events must be read in order, they must share a key so they share a partition. The partition is also the unit that gets shared out among readers, which is the thing the rest of this guide builds on. The same page says a replication factor of 3 is a common production setting, meaning three copies of each partition.

> **Test your understanding.** A topic has four partitions and records keyed by user ID. Can you rely on seeing user A's records and user B's records in the exact order they were produced? Why or why not?

**Interview-ready answer.** "A topic is Kafka's named, append-only log of records. It is split into partitions, which live on different brokers so the load can spread out. The producer decides which partition a record goes to, usually from the record's key, so all records with the same key stay together and stay in order. The key point I always make is that Kafka only guarantees order inside one partition, not across the topic, so if two events must be processed in order, they need the same key."

<a id="topic-what-is-an-offset-and-who-keeps-track-of-it"></a>

### Q. What is an offset, and who keeps track of it?

**In plain words.** An offset is a bookmark. A partition is a long numbered list of records, and the offset says how far along that list a reader has got. A consumer is a program that reads records from topics, and the consumer's offset is simply "the next line I haven't read yet" in each partition it reads.

**How it works.** The introduction says the only metadata kept for each consumer is its offset, its position in the topic, and that the consumer controls it. A consumer can therefore move back to reread old records, or jump ahead to the newest ones ([Introduction to Apache Kafka](https://docs.confluent.io/kafka/introduction.html)). Records are not deleted when they are read, so many readers can read the same records at their own pace.

The bookmark has two lives. One is the position the program is holding in memory as it reads. The other is the saved copy of that position, which Kafka calls a committed offset. If a consumer crashes, the next one to take over restarts from the last saved position, and the Confluent consumer guide says that any messages that arrived after the last commit are read again ([Kafka Consumer for Confluent Platform](https://docs.confluent.io/platform/8.4/clients/consumer.html)).

**Why it matters in practice.** The gap between "what I have processed" and "what I have saved" is where almost every delivery bug lives. Save too late and you reprocess records after a crash. Save too early and you can skip records you never finished. When you hear "at-least-once" later, this gap is what it is about.

> **Test your understanding.** A consumer processes records up to position 120 but its last saved position is 100. It crashes and restarts. Where does it start reading, and what happens to the records between 100 and 120?

**Interview-ready answer.** "An offset is a consumer's position in a partition, basically a bookmark. Kafka doesn't delete records when they're read, so each consumer keeps its own position and can rewind or skip ahead. The part that matters in production is the saved, or committed, offset. If a consumer dies, whoever takes over resumes from the last committed position, so anything processed after that point gets processed again. That gap between processed and committed is the root of duplicate handling."

<a id="topic-what-is-a-consumer-group-and-why-would-i-use-one"></a>

### Q. What is a consumer group, and why would I use one?

**In plain words.** A consumer group is a team of workers that share one pile of work. Imagine a topic's partitions as separate piles of letters. A team is formed, each pile is given to exactly one team member at a time, and together the team gets through all of the piles faster than one person could.

**How it works.** A consumer joins a group by setting the `group.id` setting. The Confluent consumer guide says that without it, the `subscribe` and `commit` calls of the Java client throw an exception ([Kafka Consumer for Confluent Platform](https://docs.confluent.io/platform/8.4/clients/consumer.html)). The configuration reference describes `group.id` as a unique string that identifies the consumer group the consumer belongs to ([Kafka consumer configs](https://kafka.apache.org/40/configuration/consumer-configs/)). Kafka then spreads the group's partitions across its members.

Suppose a topic has four partitions. With two consumers, each can take two partitions. With six consumers, only four can have a partition and two have nothing to read. The guide says exactly this: a group should have no more consumers than the partitions it reads, and the extra consumers sit idle.

**Why it matters in practice.** The number of partitions is the ceiling on how much a single group can parallelise. If one consumer is too slow, adding more instances only helps up to the partition count; after that you must add partitions. The guide also notes that group size has its own cap: the settings `group.max.size` and `group.consumer.max.size` default to 2147483647, which is effectively no limit, so in practice the partition count is what limits you.

> **Test your understanding.** A topic has three partitions and the group has five consumers. Which consumers are doing work, and what would you change to use all five?

**Interview-ready answer.** "A consumer group is a set of consumers that share a group ID and split a topic's partitions between them, with each partition read by one member of the group at a time. It's how you scale reading out: more consumers, more throughput. But the ceiling is the partition count, so a group bigger than the number of partitions just has idle members. If I need more parallelism than I have partitions, I have to add partitions, not just instances."

## Part C: Group membership and rebalancing

<a id="topic-what-does-the-group-coordinator-do-and-what-are-heartbeats-for"></a>

### Q. What does the group coordinator do, and what are heartbeats for?

**In plain words.** A team needs someone who knows who is on it. In Kafka that job belongs to the group coordinator, a part of the Kafka server side that keeps the list of group members. A heartbeat is a small "I'm still here" message each member sends to it, like a worker swiping a badge every few seconds so the front desk knows who is in the building.

**How it works.** The Confluent consumer guide says each member must send heartbeats to the coordinator to stay in the group. If the coordinator gets no heartbeat before the session timeout expires, it removes the member and triggers a [rebalance](#topic-what-is-a-rebalance-and-what-triggers-one), meaning a re-sharing of partitions among whoever is left ([Kafka Consumer for Confluent Platform](https://docs.confluent.io/platform/8.4/clients/consumer.html)). The classic protocol has two timers for this. The session timeout, `session.timeout.ms`, is how long the coordinator waits in silence before declaring a member dead, and it defaults to 45 seconds. The heartbeat interval, `heartbeat.interval.ms`, is how often members send a heartbeat, and it defaults to three seconds. The configuration reference confirms both ([Kafka consumer configs](https://kafka.apache.org/40/configuration/consumer-configs/)).

**Why it matters in practice.** The session timeout is a trade. A short timeout notices a dead consumer quickly but may also kick out a healthy one that is briefly unreachable. A long timeout tolerates blips but leaves a dead consumer's partitions unread for longer. The configuration reference adds that the broker only accepts a session timeout within a range set by `group.min.session.timeout.ms` and `group.max.session.timeout.ms`. These two settings are not supported once the newer consumer protocol is turned on; the final entry in this part explains that protocol.

**Interview-ready answer.** "The group coordinator is the server-side piece that tracks who is in a consumer group. Each member sends it heartbeats on a short interval, and if the coordinator hears nothing within the session timeout, it removes that member and the group rebalances. The trade-off is in the timeout: short means fast failure detection but more false alarms from blips, long means fewer false alarms but a dead consumer's partitions sit unread for longer."

<a id="topic-how-does-kafka-decide-which-consumer-reads-which-partition"></a>

### Q. How does Kafka decide which consumer reads which partition?

**In plain words.** Dealing out the piles of letters needs a dealer and a rule for dealing. The rule is called an assignor, and the result, who got which partitions, is the assignment. Different assignors deal differently, for example trying hard to keep as many partitions as possible with the same member each time.

**How it works.** There are two versions of the group protocol, called classic and consumer, and they differ in who does the dealing. In the classic protocol a group leader, one of the members, computes the assignment and the coordinator hands it out. In the consumer protocol the coordinator computes it itself and there is no leader ([Kafka Consumer for Confluent Platform](https://docs.confluent.io/platform/8.4/clients/consumer.html)).

On the client side, the `partition.assignment.strategy` setting lists assignors in order of preference. Its default is `RangeAssignor` and `CooperativeStickyAssignor` ([Kafka consumer configs](https://kafka.apache.org/40/configuration/consumer-configs/)). That setting applies only to the classic protocol. With the consumer protocol the server does the assigning with assignors named in `group.consumer.assignors`; `uniform` and `range` ship by default, and `uniform` is used unless a client picks another through `group.remote.assignor`. The Kafka docs map the old client names onto these: `RangeAssignor` maps to `range`, and the sticky and round-robin ones map to `uniform` ([Consumer Rebalance Protocol](https://kafka.apache.org/44/operations/consumer-rebalance-protocol/)).

**Why it matters in practice.** The choice of assignor decides how much work moves when membership changes, so it decides how painful a [rebalance](#topic-what-is-a-rebalance-and-what-triggers-one) is. The trap is thinking you can plug in your own client-side assignor everywhere: the same page says client-side assignors are not supported by the new protocol for now.

**Interview-ready answer.** "An assignor is the rule that deals partitions out to the members of a group. With the classic protocol one member acts as leader and computes the assignment, with the new consumer protocol the coordinator on the server does it. The classic default on the client is range plus cooperative sticky, and on the server the default is the uniform assignor. I'd mention that custom client-side assignors aren't supported with the new protocol yet."

<a id="topic-what-is-the-poll-loop-and-why-does-a-slow-loop-get-a-consumer-kicked-out"></a>

### Q. What is the poll loop, and why does a slow loop get a consumer kicked out?

**In plain words.** A consumer doesn't have records pushed to it. It repeatedly asks Kafka "anything new for me?" by calling `poll`, handles whatever comes back, and then asks again. That repeating cycle is the poll loop. It is like a mail carrier: each trip brings a bag of letters, and the carrier has to finish the bag and come back for the next one.

**How it works.** `max.poll.records` caps how many records one `poll` returns, and its default is 500. `max.poll.interval.ms` is the longest allowed gap between two `poll` calls, and its default is 300000 milliseconds, five minutes. If the consumer does not call `poll` in time, it is considered failed and the group [rebalances](#topic-what-is-a-rebalance-and-what-triggers-one) to give its partitions to someone else ([Kafka consumer configs](https://kafka.apache.org/40/configuration/consumer-configs/)).

Work through the arithmetic with a made-up case: suppose handling one record takes one second. A full poll of 500 records then takes 500 seconds, which is longer than 300 seconds. The consumer is healthy and still heartbeating, but it has overrun the gap between polls, so the group treats it as failed. The guide says the interval can be safely raised when the application needs more time to process messages, and that `max.poll.records` tunes how many records each loop pass handles ([Kafka Consumer for Confluent Platform](https://docs.confluent.io/platform/8.4/clients/consumer.html)).

**Why it matters in practice.** You can see this one in the wild as a consumer that keeps getting removed and rejoining even though the process is up. Handle it by processing fewer records per poll or giving the loop more time. A longer interval has a cost too: a truly stuck consumer is noticed later.

> **Test your understanding.** Processing each record takes two seconds and `max.poll.records` is 500. Roughly how long does a poll's worth of work take, and will it fit inside the default interval?

**Interview-ready answer.** "Consumers pull records with poll in a loop, and Kafka expects the next poll within max.poll.interval.ms. If processing a batch takes longer than that, the consumer is treated as failed and the group rebalances, even though the process is alive and heartbeating. The fix is to cut the work per poll with max.poll.records, or raise the interval deliberately. I check this first when I see consumers repeatedly leaving and rejoining the group."

<a id="topic-what-is-a-rebalance-and-what-triggers-one"></a>

### Q. What is a rebalance, and what triggers one?

**In plain words.** A rebalance is the group re-dealing its partitions among the members it has right now. If a team member quits or a new one arrives, the piles of letters must be shared out again so every pile still has exactly one reader.

**How it works.** The Confluent consumer guide says rebalancing reassigns partitions when members join or leave ([Kafka Consumer for Confluent Platform](https://docs.confluent.io/platform/8.4/clients/consumer.html)). Putting this guide's earlier entries together, a rebalance starts when one of three things happens:

1. A member joins the group, for example a new instance starting up.
2. A member leaves or is removed: it shuts down, or the coordinator stops hearing its heartbeats before the session timeout.
3. A member overruns its poll interval, so it is considered failed.

After the trigger, the partitions are reassigned by the assignor, and each member learns its new set.

**Why it matters in practice.** A rolling restart of an application is a series of joins and leaves, so it can cause a series of rebalances. Rebalances also cost time: partitions that are being moved are not being read while the group settles. The Kafka docs say the new protocol was designed to shorten rebalances by removing a global synchronisation barrier, which tells you the old one had such a barrier ([Consumer Rebalance Protocol](https://kafka.apache.org/44/operations/consumer-rebalance-protocol/)). Watch for a group that rebalances over and over with no deploy going on; that usually points at heartbeats or poll timing.

> **Test your understanding.** Your consumers rebalance every few minutes with no deploy. Which two timers from the earlier entries do you check first?

**Interview-ready answer.** "A rebalance is the group redistributing partitions among its current members. It's triggered when someone joins, leaves, gets removed for missing heartbeats, or overruns the poll interval. While it happens, the affected partitions aren't being read, so frequent rebalances hurt throughput. If I see a group rebalancing with no deploy, I look at session timeout and poll interval first, because those are the two ways a healthy-looking consumer gets removed."

<a id="topic-why-can-a-rebalance-stop-the-whole-group-and-how-does-cooperative-rebalancing-help"></a>

### Q. Why can a rebalance stop the whole group, and how does cooperative rebalancing help?

**In plain words.** To revoke a partition means to take it away from the member that was reading it. In the older, eager style, everyone hands back every partition and waits for the new deal, like all diners standing up and leaving the table whenever one person changes seats. A cooperative rebalance only moves the people whose seats actually change.

**How it works.** The Confluent consumer guide states that with eager assignors every rebalance revokes all partitions, whereas `CooperativeStickyAssignor` and the consumer protocol revoke only the partitions that move ([Kafka Consumer for Confluent Platform](https://docs.confluent.io/platform/8.4/clients/consumer.html)). The Java client's default strategy list includes `CooperativeStickyAssignor` ([Kafka consumer configs](https://kafka.apache.org/40/configuration/consumer-configs/)).

Take a suppose-case of a topic with six partitions read by three consumers, two partitions each. A fourth consumer joins. Under eager rebalancing all six partitions are revoked from their readers and handed out again, so reading stops everywhere briefly. Under cooperative rebalancing only the partitions that need to move to the new member are revoked, and the other consumers keep reading the rest.

**Why it matters in practice.** The revoke step is also your last chance to save progress. The guide says the `onPartitionsRevoked` callback is the last chance to commit offsets for the partitions being taken away, so a common pattern is a synchronous commit there. Skipping it means records handled since the last commit are read again by the next owner.

> **Test your understanding.** Under eager rebalancing, a group of ten consumers gets one new member. How many partitions are revoked, and how does that differ from cooperative?

**Interview-ready answer.** "With eager rebalancing every member gives up all its partitions on every rebalance, so the whole group pauses. Cooperative rebalancing, and the new consumer protocol, only revoke the partitions that actually have to move, so most consumers keep working. Either way, the revoke callback is the last chance to commit offsets for the partitions you're losing, so I commit there to avoid the next owner reprocessing records."

<a id="topic-what-is-static-membership-and-when-is-it-worth-using"></a>

### Q. What is static membership, and when is it worth using?

**In plain words.** Normally a consumer that leaves a group is forgotten, and when it comes back it is a stranger and gets a fresh deal. Static membership gives a consumer a fixed name tag so the group recognises it when it returns, like a reserved seat that is kept for a short while.

**How it works.** You set `group.instance.id` to a non-empty string. That makes the consumer a static member, and the reference says only one instance with that ID can be in the group at a time. Without it, the consumer is a dynamic member, the traditional behaviour. The reference says to pair it with a larger session timeout to avoid rebalances caused by brief outages such as process restarts ([Kafka consumer configs](https://kafka.apache.org/40/configuration/consumer-configs/)).

The idea: a restart that finishes inside the session timeout does not make the group give the partitions away, because the member's seat is still held.

**Why it matters in practice.** The cost is slower failure handling. For a static consumer that has shut down, partitions are not reassigned until the session timeout expires, and the reference says the same wait applies to a static consumer that overran its poll interval. So choose the larger session timeout knowingly: a really dead instance leaves its partitions unread until then. The timeout default is 45 seconds, and the broker restricts its allowed range ([Kafka consumer configs](https://kafka.apache.org/40/configuration/consumer-configs/)). Also note that the session timeout setting is not supported under the new consumer protocol.

> **Test your understanding.** You run each instance with a fixed instance ID and a session timeout longer than your restart time. A pod crashes and never comes back. What happens to its partitions, and for how long?

**Interview-ready answer.** "Static membership means giving each consumer a stable group.instance.id so the group recognises it when it returns. Combined with a session timeout longer than a typical restart, a quick restart doesn't trigger a rebalance at all. The trade-off is that if an instance really dies, its partitions aren't reassigned until the session timeout runs out, so I size that timeout to my restart time rather than just making it huge."

<a id="topic-what-is-the-new-consumer-rebalance-protocol-and-how-do-i-turn-it-on"></a>

### Q. What is the new consumer rebalance protocol, and how do I turn it on?

**In plain words.** The consumer rebalance protocol is the agreed set of messages by which consumers and the Kafka server settle who reads what. Kafka added a second, newer version of it, called the consumer protocol (the design is known as KIP-848), alongside the older classic protocol. Its goal is a rebalance that no longer makes everyone wait together.

**How it works.** The Kafka documentation says the new protocol aims to improve group scalability, simplify consumers and shorten rebalances by removing the global synchronisation barrier. It is generally available as of Kafka 4.0. On the server it is controlled by the `group.version` feature flag. On the client it is not on by default: you set `group.protocol=consumer`. The same page lists the timeline: 3.7 was early access, 4.0 is generally available, in 5.0 the consumer protocol becomes the default for the Java client while classic stays supported, and in 6.0 the client supports only the consumer protocol ([Consumer Rebalance Protocol](https://kafka.apache.org/44/operations/consumer-rebalance-protocol/)). The default for `group.protocol` in the 4.0 client configuration is `classic` ([Kafka consumer configs](https://kafka.apache.org/40/configuration/consumer-configs/)).

When it is enabled, the client settings `heartbeat.interval.ms`, `session.timeout.ms` and `partition.assignment.strategy` are no longer usable; the server sets the heartbeat interval and session timeout with `group.consumer.heartbeat.interval.ms` and `group.consumer.session.timeout.ms`. Groups convert between classic and consumer types when they are empty, and a rolling upgrade without downtime is possible, as long as the classic group's assignor embeds no custom metadata.

**Why it matters in practice.** Two limits matter in an interview. Client-side assignors are not supported, and rack-aware assignment is not fully supported yet, per the same page. If your system depends on a custom client-side assignor, the new protocol is not a drop-in.

**Interview-ready answer.** "The new consumer protocol, KIP-848, moves the assignment work to the coordinator on the server and removes the group-wide barrier, so a rebalance only affects the consumers whose partitions change. It's generally available now but opt-in on the client with group.protocol set to consumer, and heartbeat, session timeout and assignor settings move to the server side. The caveats are that client-side assignors aren't supported and rack-aware assignment isn't fully supported yet."

## Mini glossary

| Term | Meaning | Taught at |
| --- | --- | --- |
| topic | named, append-only log of records | [topic and partition](#topic-what-are-a-kafka-topic-and-a-partition) |
| partition | one of the smaller logs a topic is split into | [topic and partition](#topic-what-are-a-kafka-topic-and-a-partition) |
| offset | a consumer's position in a partition | [offset](#topic-what-is-an-offset-and-who-keeps-track-of-it) |
| consumer group | consumers sharing a group ID and splitting partitions | [consumer group](#topic-what-is-a-consumer-group-and-why-would-i-use-one) |
| heartbeat | periodic "still here" message to the coordinator | [coordinator](#topic-what-does-the-group-coordinator-do-and-what-are-heartbeats-for) |
| assignor | the rule that deals partitions to members | [assignment](#topic-how-does-kafka-decide-which-consumer-reads-which-partition) |
| rebalance | re-dealing partitions among current members | [rebalance](#topic-what-is-a-rebalance-and-what-triggers-one) |
| static member | consumer with a fixed `group.instance.id` | [static membership](#topic-what-is-static-membership-and-when-is-it-worth-using) |

## Full beginner definitions

- **Broker:** a server that stores partitions. See [topic and partition](#topic-what-are-a-kafka-topic-and-a-partition).
- **Producer:** a program that writes records to a topic. See [topic and partition](#topic-what-are-a-kafka-topic-and-a-partition).
- **Consumer:** a program that reads records from topics. See [offset](#topic-what-is-an-offset-and-who-keeps-track-of-it).
- **Revoke:** take a partition away from the member that was reading it. See [cooperative rebalancing](#topic-why-can-a-rebalance-stop-the-whole-group-and-how-does-cooperative-rebalancing-help).

## Sources

- [Introduction to Apache Kafka (Confluent)](https://docs.confluent.io/kafka/introduction.html)
- [Kafka Consumer for Confluent Platform](https://docs.confluent.io/platform/8.4/clients/consumer.html)
- [Kafka consumer configs (Apache Kafka 4.0)](https://kafka.apache.org/40/configuration/consumer-configs/)
- [Consumer Rebalance Protocol (Apache Kafka 4.4 docs)](https://kafka.apache.org/44/operations/consumer-rebalance-protocol/)

## How to add a new Q&A

```markdown
<a id="topic-<slug>"></a>

### Q. <the question, phrased as a learner would ask it>

**In plain words.** <definition from zero knowledge, with an analogy>

**How it works.** <mechanism with worked numbers, steps or code>

**Why it matters in practice.** <the production trap or cost>

**Interview-ready answer.** "<60-120 words, first person, spoken voice>"
```
