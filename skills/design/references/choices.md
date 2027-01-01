# Structures and patterns

Start from the problem in the first column. If your problem is not there, you may not need a pattern.

## Overall structure

| Structure | Good when | Think twice when |
| --- | --- | --- |
| One application with clear modules | Small team, one product, needs still changing | Parts really must scale or deploy separately |
| Layers: interface, rules, storage | Ordinary business applications | Every change passes through every layer for no benefit |
| Core with adapters around it | Rules matter more than technology, or outside services may change | The application is mostly forms over a database |
| Separate services | Several teams, or parts with very different load or failure needs | One team, or no automated deployment and monitoring yet |
| Events and queues | Work can happen later, or many parts react to one event | People need an immediate, consistent answer |
| Pipeline of steps | Data is transformed in stages | Steps need to talk back and forth |
| Hosted functions | Rare or uneven traffic, small independent jobs | Long-running work, or a tight response time after idle periods |

## Inside the code

| Problem | Pattern | Think twice when |
| --- | --- | --- |
| The way something is done must be swappable | Strategy | There is only one way and no second in sight |
| Creating an object needs a decision or several steps | Factory or Builder | A constructor is clear enough |
| Others must react when something changes | Observer, or events | The order matters, or the chain becomes hard to follow |
| An outside library does not fit your code | Adapter | You control both sides |
| A complicated part needs a simple front | Facade | It starts collecting unrelated jobs |
| Behaviour depends on the stage something is in | State | There are two stages and one `if` |
| Extra behaviour around an existing object | Decorator | The layers hide what really happens |
| Actions must be undone, queued or logged | Command | A plain function call would do |
| Storage details leak into the rules | Repository | The framework already provides this |
| Exactly one shared instance | Create one at start-up and pass it in | Singleton hides a dependency and makes tests affect each other |

## Signs of trouble

- One part knows about everything, or is changed in every commit.
- Two parts depend on each other, directly or in a circle.
- A small change touches many files.
- A class is passed a flag that switches between two jobs.
- Inheritance is used to share code between things that are not the same kind of thing. Passing in a helper object is usually simpler.
