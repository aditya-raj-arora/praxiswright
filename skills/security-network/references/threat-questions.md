# Threat questions

Ask these at each place where trust changes. The six groups follow STRIDE, a widely used way of sorting threats.

| Group | Ask | Common defences |
| --- | --- | --- |
| Pretending to be someone else | Could someone sign in as another user, reuse a session or link, or fake a message from another service? | Strong sign-in, short sessions, signed messages |
| Changing things they should not | Could a request, file, price or cookie be altered on the way or on the device? | Check on the server, signatures, database rules |
| Denying they did it | If there were a dispute, could we show what happened? | A record of important actions that users cannot edit |
| Seeing things they should not | Could someone read another person's record by changing a number in the address? Do errors, logs or files reveal too much? | A check for every record, plain error messages, private storage |
| Stopping it working | Could one user make it slow or expensive for everyone? | Limits on size and rate, timeouts, budget alerts |
| Gaining more power | Could a normal user reach an administrator's function, or make the server run something? | Refuse by default, least privilege, no running of input as code |

## Questions for particular features

- **Password reset:** Does the page reveal which addresses have accounts? Does the link expire, and work only once?
- **File upload:** Are size and real type checked? Is the file stored where it cannot be run, under a name you chose?
- **Fetching an address the user supplies:** Can it be pointed at internal machines?
- **Payment:** Is the amount taken from the server and not the browser? Is the payment confirmed by the provider and not only by the return page?
- **Sharing links:** Can they be guessed? Can they be switched off?
- **Administration:** Is it protected separately, and are its actions recorded?
- **Artificial intelligence features:** Can text in a document or message change what the assistant does? What is it able to do without a person agreeing? Which data is sent to the provider?
- **Deleting an account:** Is the data really removed, including from exports and backups after a stated time?

For a wider check on a web application, compare it with the current OWASP Top 10, and with the OWASP Application Security Verification Standard at Full level.
