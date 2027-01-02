# Browser

Gives your agents a real browser. They open a page, read, click and fill it, and look at it. It needs Google Chrome and Node.

<img src="window.webp" width="760" alt="The agent opened the cart at the size of a phone. Its picture stands below the answer.">

It's a kit for [furb](https://github.com/uael/furb). In a session, type:

```
/install browser
```

Then write `Open example.com in the browser and show me a picture of it`. The first time, furb asks whether to add the kit [MCP](https://github.com/uael/furb-mcp) too, because the agent steers Chrome through it. Then the agent opens the page and puts the picture into the conversation.

You need Google Chrome, and [Node](https://nodejs.org) 20.19, 22.12, or 23 and newer.

## What you can ask

- `Fill in the sign-up form on localhost:3000 and tell me what breaks`
- `Look at the start page as a phone shows it`
- `Which errors are in the console?`

## Your own Chrome

The browser of the agent starts empty. It has none of your accounts and shows no window. If a page needs you to be signed in, say `Do it in my own Chrome`. Chrome then asks you before it lets the agent in. The agent is told to do only what you asked for there, and to send, buy or delete nothing that you didn't name.

This needs Chrome 144 or newer. Allow remote debugging there once, at `chrome://inspect/#remote-debugging`.

## Limits

- What the agent reads and sees on a page goes to your model.
- The browser closes after half an hour in which no agent used it, and its pages are gone.
- To look at a page, the agent uses the kit images, which comes with furb. If you turned it off, `/kits` turns it on again.
- If your terminal can't draw pictures, you see the name of the picture, and a click opens it.
