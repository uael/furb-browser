# Browser, a kit of [furb](https://github.com/uael/furb2)

Your agents open a page in a real Chrome, read, click and fill it, and look at it. `p = await browser("localhost:3000")`, `await p.click("1_5")`, `await p.look()`.

It is a browser with nothing of yours in it. Ask for your own Chrome, with your sign-ins, and an agent does there what you named and nothing else: Chrome asks you first.

To begin, type `/install uael/furb-mcp`, then `/install uael/furb-browser`.

Try this first: write `Open example.com in the browser and look at it`. The picture of the page stands below the program of the agent.

It needs Chrome, Node and the kit [mcp](https://github.com/uael/furb-mcp), which has to be on.

`check.py` holds its laws on a real Chrome. In the folder of furb: `PYTHONPATH=check uv run -q --no-project -p 3.14 --with pillow python -B ~/.furb/home/kits/browser/check.py`
