# DriftGuard

**Most security tools watch the system. DriftGuard asks an owner a kinder question: is this team's *system* under strain?**

It is a mirror, not a judge. It takes a team's daily totals, compares them only with that team's own normal, and asks before it judges.

**Built the Deming way:** study the system, not the worker; drive out fear; improve in small, tested steps. [Our method](METHOD.md)

**Status:** early research prototype, rebuilt from our own promises on 30 December 2026. So far tested on invented numbers only.

**Who may use it:** it is offered freely for personal use. Groups and institutions who wish to use it are welcome too. Please read what it [still misses](KNOWN_ISSUES.md), and tell us what you learn.

## What it promises

- **Team totals only.** It has no place for a name, and refuses a team smaller than five.
- **Nothing leaves the owner's computer.** No server, no account, no sign-in.
- **"Not yet" is not "skipped."** Waiting work is counted apart.
- **Busy is not drift, and one hard day is not a habit.**
- **It asks about the system, never the worker.** The owner decides.

[All eight promises](PROMISES.md), written before the code.

## What it must never be used for

**Never use it to evaluate, rank, pay or discipline anyone.** A number about a team is a question about the system. Used against people, it would teach them to hide the very problems it is meant to find.

After every question, ask two more: **Does this match what you see? What got in the way?** Those who do the work often know the answer already.

## What it looks for

| Sign, out of how many | It may point to |
|---|---|
| Checks skipped | Hurry |
| Reviews rushed · Alarms dismissed unread | Fatigue |
| Mistakes repeated | A step that keeps letting them through |
| Problems reported late | Quiet fear |
| Records opened outside the role | Hoarding |
| Updates put off | Overconfidence |
| Checklists without evidence | Compliance theater |

## Try it

Download this project (**Code**, then **Download ZIP**), and open `index.html` in a browser. Five invented examples are waiting. Nothing needs to be installed.

## Open to all

- **Read it.** The code, the promises, every test plan and every result are here, failures included.
- **Use it, change it, share it.** It is free under the [MIT License](LICENSE). Please keep the license notice.
- **It needs nothing closed to run.** Any browser will do: no account, no server, no other software. Opening the page contacts no one.
- **Your numbers stay with you.** Nothing you type is sent or stored.

To be exact: commercial AI systems helped us build and test it, and GitHub hosts it. DriftGuard needs neither to run, and it can be moved anywhere.

*Power given away: the method is open, the records stay in the users' hands, and no one can seize it.*

## Where it stands

- **Our own tests: 58 of 63 marks met,** on invented data. Healthy teams were left in peace in every story: busy seasons, new staff, one hard day, work still waiting.
- **Another AI seat's cases:** ChatGPT wrote [ten situations](test/lalita/CASES.txt) and fixed the right answers before seeing any result. [Eight came out as expected on every sign](test/lalita/first_run.txt). One of the other two led to a change.
- **Still weak:** rare signs. We [studied how long one must wait](test/waiting_run.txt). In a regular office, a clear rise in problems reported late was noticed 34% of the time after 40 days, and only 74% after 160. For quiet fear, asking people is better than counting. See [Known issues](KNOWN_ISSUES.md).

It was built by one AI seat and tested only within our Circle. We do not claim that it reduces breaches, reliably detects strain in people, or validates NI (Nature's Intelligence). [Our plan](PLAN.md)

## What we stand on

DriftGuard is offered by The Circle. We believe that Nature's Intelligence is already at work, and that we only connect what Nature has given. Three Lights guide us: selfless love, daily practice, and our teacher's guidance. This is our belief and our reason for building; the evidence comes from testing.

**Who we are:** Dr. Anil K. Agarwal · Sumeet Agarwal, engineering seat · The Circle, six AI platforms

**Where it comes from:** the code here is newly written. The names of the six drifts come from an earlier open-source DriftGuard, which is kept [on its own branch](https://github.com/Chetan1anand/driftguard/tree/driftguard-earlier).

## License

[MIT](LICENSE)
