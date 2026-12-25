# Demo script: Daikibo Machine Downtime

Video: [DEMO_VIDEO.mp4](./DEMO_VIDEO.mp4) (48 s, Real Output)

| Time | On screen | Narration |
|---|---|---|
| 0:00-0:09 | Title card | Four factories, one question: which machines stop the most? This is the task from the Deloitte Australia job simulation. |
| 0:09-0:17 | Architecture diagram | Machines send a status every ten minutes. Each unhealthy message counts as ten minutes of downtime. |
| 0:17-0:28 | Downtime from the raw file | I counted it again in Python, from more than one hundred and sixty thousand readings. The Seiko factory has the most downtime, and the laser welder causes it. |
| 0:28-0:36 | Downtime by factory and machine | The charts show the same answer. Shenzhen is close behind, while Berlin has almost no downtime. |
| 0:36-0:41 | The Tableau dashboard | This is the original dashboard, made in Tableau for the task. |
| 0:41-0:47 | How to run and status | The second task, on pay equality, is in the Excel file. |

<!-- detailed-video:start -->
## Detailed video

Video: [DEMO_VIDEO_DETAILED.mp4](./DEMO_VIDEO_DETAILED.mp4) (3:07, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | One laser welder, eight hours down | In this practice case, one machine caused all the downtime of a whole factory. Then I found that the dates could not be trusted. |
| 0:08 | Which machine stops the factory? | A company has four factories, and every machine sends a message every ten minutes. Nobody can read all of them. |
| 0:15 | Which machine stops the factory? | The question is simple: where does production stop most often? |
| 0:19 | What it can do | These are the main features. Telemetry from four factories. Downtime by factory and machine. |
| 0:27 | What it can do | Also: tableau dashboard. Pay equality table in Excel. |
| 0:32 | Architecture | The messages come as one large file. |
| 0:36 | Architecture | Each unhealthy message counts as ten minutes of downtime. |
| 0:40 | Architecture | I made the dashboard in Tableau, and checked the numbers in Python. |
| 0:44 | Architecture | Both give the same answer. |
| 0:47 | One run, step by step | Here is one run, step by step. Load the telemetry. Mark unhealthy readings. |
| 0:54 | One run, step by step | Then: add up ten minutes for each. Compare factories, then machine types. |
| 1:00 | How the code is organised | The code has 4 main parts: telemetry, dashboard, check and equality task. |
| 1:06 | How the code is organised | The best place to start reading is the first one. Its job: one month of readings. |
| 1:12 | The whole calculation | One message becomes one row: the factory, the machine, and if something is wrong. |
| 1:18 | The whole calculation | Then the bad rows are counted for each factory, and turned into hours. |
| 1:23 | The answer | Seiko has eight hours of downtime. Shenzhen is close, with seven. |
| 1:28 | The answer | In Seiko, only one machine is the reason: the laser welder. |
| 1:33 | The same as a chart | A chart shows it at once. Berlin has almost no problem, so ask what Berlin does better. |
| 1:40 | The dashboard for the manager | In Tableau, you click on a factory, and the second chart shows its machines. So a manager needs no code. |
| 1:48 | Can we trust the dates? | Before I draw a time line, I check the times. Each machine has more than four thousand readings. |
| 1:55 | Can we trust the dates? | But there are only one hundred and forty four different times. Each one appears thirty one times. |
| 2:01 | What that means | The number of hours is still correct, because each message counts once. |
| 2:06 | What that means | But you cannot say on which day a machine stopped. The day is probably lost in the export. |
| 2:13 | A small habit | I like to check a dashboard with a few lines of code. |
| 2:17 | Design choices | Why is it built this way? Simple counting is enough for a clear answer. |
| 2:22 | Size and tools | It is built with Tableau, Excel, Python and pandas. |
| 2:27 | Size and tools | In total, it has about 22 lines of code in 4 files. There are no automated tests yet. |
| 2:34 | What a reviewer should know | Ten minutes for each message is an assumption. A short stop between two messages stays invisible. |
| 2:40 | What a reviewer should know | Eight hours came from one single machine. Look at its repair log before you buy a new one. |
| 2:47 | What a reviewer should know | This is a simulation for learning, not a job at the company. |
| 2:51 | Run it yourself | To run it yourself, there are three commands. You find them in the README. |
| 2:56 | Run it yourself | Its status today: completed, results reproduced. |
| 3:01 | Closing card | Counting was enough. But check the clock before you trust the calendar. |

<!-- detailed-video:end -->
