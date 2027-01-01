# Normal forms, by example

The idea behind all of them: each fact is stored once, in the table it is about.

A college library keeps one table:

| loan_id | member_id | member_name | books | branch_id | branch_phone |
| --- | --- | --- | --- | --- | --- |
| 1 | 7 | Asha | B1 Emma, B4 Dune | 2 | 555-0102 |

**First normal form: one value in each cell.** "B1 Emma, B4 Dune" cannot be searched or counted reliably. Use one row for each book in a loan. The key becomes (loan_id, book_id).

**Second normal form: every other column depends on the whole key.** The title depends only on book_id, not on the loan. If it stays, renaming a book means changing many rows. Move it to `book`. The member and branch depend only on loan_id, so they belong in `loan`.

**Third normal form: no column depends on another non-key column.** In `loan`, the member's name depends on member_id and the phone number depends on branch_id. Move them to `member` and `branch`.

Result:

| Table | Columns |
| --- | --- |
| member | **member_id**, name |
| branch | **branch_id**, phone |
| book | **book_id**, title |
| loan | **loan_id**, member_id, branch_id |
| loan_item | **loan_id, book_id** |

**Test it** by asking three questions:

- **Change:** can I change one fact by changing one row? A branch phone number: yes.
- **Add:** can I record something before anything else exists? A new book that nobody has borrowed: yes.
- **Delete:** if I delete a row, do I lose an unrelated fact? Removing a loan keeps the member: yes, it is safe.

**When a copy is right.** Some values look repeated but are a different fact. The price paid on an order is not the current price of the product, so store it on the order. History is not duplication.
