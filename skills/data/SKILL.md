---
name: data
description: Design how an application stores and processes data before the tables or algorithms are built. Covers entities and keys, normal forms, SQL versus other stores, indexes, transactions, simultaneous updates, migrations, recovery, and choosing data structures or algorithms by expected size. Use this when someone is designing a database, schema or data model, drawing an ER diagram, choosing a database, adding tables to a real application, or asking how to handle a large or slow data operation. Do not use it to write or fix a single query, to analyse a dataset, or to solve a practice coding problem.
license: MIT
---

# Data

Data outlives code. A wrong function can be replaced this afternoon, but a wrong table has to be migrated with real data inside it. Spend the care here.

## Set the depth

Read `profile.md`, `requirements.md` and `design.md` in `docs/engineering/` if they exist, and look at the existing schema and migrations. Without a profile, judge the level yourself and say so.

- **Light:** the tables or structures in a short list.
- **Standard:** a **Data** section in `design.md` covering the steps below.
- **Full:** the same, plus a data dictionary, how long each kind of data is kept, and a tested restore.

## 1. Start from the questions

List what the application must answer and change, how often, and the size expected in the first year. "Show a student's current loans, hundreds of times a day, 20,000 loans" says more about the right design than a list of nouns. Mark guesses as guesses.

## 2. Model the facts

- Give each kind of thing a table, and each table a primary key that never changes and has no meaning outside the system.
- Work out each relationship: one to many, or many to many through a joining table. Put real information, such as the date someone joined, on the joining table.
- Store each fact once. If changing one fact means updating several rows, split the table. Aim for third normal form; [references/normal-forms.md](references/normal-forms.md) has a worked example.
- Duplicate data on purpose only, after measuring a problem. Record which copy is the true one and what keeps them in step.
- Put the rules in the database as well as the code: required, unique, foreign key and check constraints. Code has more than one way in, including scripts and future applications.

Take care with money (exact decimals or whole minor units, never floating point), time (store the instant in UTC, and keep the time zone when a future local time matters), names (do not assume first and last), and deletion (what happens to everything that points to this row).

## 3. Choose the store

A relational database is a sound default. Choose something else for a reason you can state: documents that are always read whole, very fast lookups by key, search by meaning or text, time series, or heavily connected data. Each extra store is one more thing to back up, secure and keep in step.

## 4. Make the common questions fast

- Index the columns used to filter, join and sort in the frequent queries. In an index on several columns, order matters: it helps queries that use the leading columns.
- Each index slows down writes and uses space. Do not index everything.
- Look for one query per row in a loop, lists with no limit, and loading whole records to count them.
- Check with the database's own query plan on a realistic amount of data. Ten test rows make every design look fast.

## 5. Protect it when things overlap

- Group changes that must succeed or fail together in one transaction, and keep it short. Do not wait for a network call inside it.
- For each value that two people could change at once, such as stock or seats, choose a method: a single conditional update, a version number checked on save, a lock, or a unique constraint. The same goes for limits, such as two bookings each or five wrong passwords. Reading a value and then writing it back is how the last seat gets sold twice.
- Decide how a repeated request is recognised, so that a retry does not create a second order.

## 6. Plan for change and loss

- Change the schema only through migration files kept in version control. On a live system, add the new shape, move the data, switch the code, and remove the old shape later.
- Back up before any migration that deletes or rewrites data, and get the user's clear agreement before running one.
- Decide how much recent data could be lost and how long recovery may take. A backup that has never been restored is only a hope.
- Say which fields are personal, who can read them and when they are deleted. Use invented data for testing.

## Choosing a structure or algorithm

1. State the largest input you expect and how quickly the answer is needed.
2. Pick by the operation done most often: look up by key, keep in order, take the smallest, add at one end, find connections.
3. Estimate how the work grows. A nested loop over 1,000 items is a million steps, which is usually fine. Over 1,000,000 items it is a million million, which is not.
4. Prefer the standard library. Write your own only when it cannot do the job.
5. If two choices are both fast enough, take the clearer one. If speed matters, measure with realistic data before and after.

Record in `design.md` the entities and keys, the reason for each index, how simultaneous updates are handled and any deliberate duplication, with the requirement IDs they serve. If the user skips a step, note it under **Skipped steps** in the profile, if there is one.
