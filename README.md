# BreakReminderApp - Windows Desktop Break Timer

**Original application code: MIT.** Python/Tkinter components and the externally cited AOA reminder convention retain separate ownership; see [LICENSES.md](LICENSES.md).

Built a small Windows desktop utility that prompts screen users to take periodic breaks through a popup, countdown and system sound.

The Python/Tkinter application provides a configurable 1-240-minute interval, Start/Stop/Pause/Resume controls and local JSON persistence for the interval. Timer callbacks now run through Tkinter's event loop, with cancellation on pause/stop and a nonblocking reminder countdown. This removes the earlier duplicate-thread behavior after repeated pause/resume.

Sarthak Kulkarni's contribution includes the utility design, implementation and review of AI-assisted coding. Python, Tkinter and winsound are external platform components. The 20-20-20 reminder convention is credited to the American Optometric Association; it is not an original medical method.

This is a simple reminder tool. It does not diagnose, prevent or treat Computer Vision Syndrome, and no clinical benefit has been measured. The current desktop app is Windows-specific; volume controls, health tracking, analytics and cross-platform installers are not implemented in the default branch. A separate unmerged web branch is not part of the shipped desktop utility.

No cloud service, shared credential or provider API key is needed. The original December 2024-January 2025 development period is retained; the first repository commits are from February 2025.

Public overview, source and acknowledgements: https://combustrrr.github.io/project-overviews/break-reminder/

## Run on Windows

Install Python with Tk support, then run:

```powershell
python BreakReminderApp.py
python -m unittest test_timer -q
```

Uses only Python standard-library modules. No pip dependency or cloud credential is required. `settings.json` stores only the interval beside the script. Sound uses Windows winsound. The interval field is in minutes (1-240).

See [credits](CREDITS.md), [rights](LICENSES.md) and [review](docs/PORTFOLIO_REVIEW.md).

## Public project overview and QR card

Read the [public project overview](https://combustrrr.github.io/project-overviews/break-reminder/) or use the
[QR card and downloadable summary](docs/portfolio/README.md). Source-code
visibility, application licences and third-party rights remain unchanged.

## Open-source licence

Original application code is [MIT licensed](LICENSE). External platform components and the cited AOA reminder convention retain their own ownership and terms; see [LICENSES.md](LICENSES.md).
