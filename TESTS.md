# Manual Test Record

| Test | Steps | Expected result | Actual result |
|---|---|---|---|
| Baseline | Add, display, complete and remove a task | All four actions work | All four actions worked (Pass) |
| Persistence | Add a task, exit, run again, choose 2 | The task is still there |Task was still there (Pass) |
| Validation: title | Add a task with an empty title | Invalid task information. |Invalid task information. (Pass) |
| Validation: priority | Enter priority 5 | Invalid task information. |Invalid task information. (Pass) |
| Validation: hours | Enter hours abc | Invalid task information. | Invalid task information. (Pass)|
| Feature | Search "READ" for the task "Read book" | The task is shown |Read book was shown (Pass) |
| Boundary: no match | Search "xyz" | No tasks found. |No tasks found. (Pass) |
| Boundary: empty | Press Enter without a keyword | Keyword cannot be empty. |Keyword cannot be empty. (Pass) |
