The conversation view, for a chat with a bot, a person or a system, or any log of messages: the other side's messages as plain text beside a small letter tile, the owner's messages right aligned on `paper-sunken`, quiet one-line tool notes between them, and the composer as the foot of the same frame.

```html
<section class="sel-frame">…title Chat in the border, "Enter to send" as data…
  <div class="sel-frame-body"><div class="sel-chat">
    <article class="sel-msg">
      <span class="sel-avatar sel-avatar-sm" aria-hidden="true">S</span>
      <div class="sel-msg-head"><b>Selective</b><span class="sel-num">13:55</span></div>
      <div class="sel-msg-body"><p>…</p></div>
      <div class="sel-msg-foot"><a class="sel-action" href="#">Reply</a></div>
    </article>
    <div class="sel-toolline"><i class="sel-dot sel-dot-ring sel-dot-muted"></i><span>Asked builderbot to queue 2 searches</span><a class="sel-action" href="#">Details</a></div>
    <article class="sel-msg sel-msg-me">
      <div class="sel-msg-head"><b>You</b><span class="sel-num">14:10</span></div>
      <div class="sel-msg-body"><p>…</p></div>
    </article>
  </div>
  <div class="sel-chat-foot"><div class="sel-composer">
    <button class="sel-btn sel-btn-neutral sel-btn-icon" type="button" aria-label="Attach a file">…</button>
    <textarea class="sel-composer-input" rows="1" placeholder="Message Selective" aria-label="Message Selective"></textarea>
    <button class="sel-btn sel-btn-good sel-btn-icon" type="button" aria-label="Send">…</button>
  </div></div></div>
</section>
```

- A bot's message has no box: tile, name and time (`sel-num`), then the text at 16/26. It is at most 780px wide. The owner's message has no tile, sits on the right on `paper-sunken`, at most 85% of the column.
- Messages are `space-6` (32px) apart. A day starts with a `Group` heading ("Today").
- A tool line says in one sentence what the bot did, with a ring dot and a Details link. It is not a message and has no time.
- Reply (and other message actions) sit in `sel-msg-foot`; show them on the latest message and on hover or focus for the rest.
- Something the bot needs approved is a `Notice` (`sel-notice-warn`) in the log, with Allow and Deny.
- Send is the only button in a chat. Reply, Details and the rest are links.
- A reaction answers a message with one icon instead of a sentence. It is always an icon from the set, never an emoji: the Reactions group (32 of them: faces such as `smile`, `laugh`, `sob`, `skull`, `heart-eyes` and `cool`, gestures such as `thumbs-up`, `hand` and `hundred`, and party things such as `party`, `cake` and `balloon`) plus `check`, `check-all`, `lightbulb`, `star` and `flame`. Pick the face a person would pick; a bot keeps to the few that fit what it did.
- Bots react to the owner's messages to acknowledge them without a full reply: `eyes` is seen and working on it, `check` is done, `thumbs-up` is agreed, `heart` is thanks, `party` is good news. A bot puts one reaction on a message and swaps it when its state changes (`eyes`, then `check`). It never reacts to its own messages, and a question, a refusal or something that needs approval gets words, not a reaction.
- A reaction is a `sel-react` chip: 28px high, a 1px `line-strong` border, a 16px icon and an optional count (`sel-num`) when more than one has the same. Chips sit in `sel-reacts sel-msg-react` under the message, right aligned under the owner's. A bot's reaction is a `span` with `role="img"` and an `aria-label` that names who and what ("Selective reacted: seen"). One you added is a `button` with `aria-pressed="true"`, and pressing it again removes it. A chip has no colour of its own.
- To react to a bot's message, the owner uses a `React` link in `sel-msg-foot` (on the latest message, and on hover or focus for the rest, always visible on touch), which opens a row of up to six `sel-react` buttons.
- The composer is three fixed cells in a grid: the attach button (44px), the message box (everything left over) and Send (44px). Both are the same outlined square icon button (`sel-btn sel-btn-icon`): attach is `sel-btn-neutral` with the `attach` icon, Send is `sel-btn-good` with the `send` icon, and each has an `aria-label`. Same shape and size, only the colour differs, so nothing in the row can squeeze anything else.
- One chat, one frame. The composer is the foot of the chat frame, never a second frame: a `sel-chat-foot` strip with a 1px line above it, edge to edge, and that line turns ink when the input has focus. Only the log scrolls; the title and the composer stay put, and the frame fills the height of the page.
- The message box grows upwards as you type: one line to start, up to six lines, then it scrolls inside itself. The attach button and Send stay at its bottom edge, and the log above shrinks to make room. It is a `textarea` with `rows="1"`; `field-sizing: content` does the growing in current browsers, and where that is missing set its `height` from `scrollHeight` (to a 164px cap) on every input. Enter sends and Shift+Enter adds a line on a computer; on a phone Enter adds a line and only Send sends.
- The log gets the room. Context a chat does not need on screen (files, memory, routines, activity, access, edit, switching to another bot) lives in one "…" menu in the page header, not in side frames or tabs.
- Opening a bot, from a list, a widget or a link, opens its chat. There is no separate bot overview in between; the details are reached from that menu.
- Messages keep the writer's own casing and words. Never restyle what a bot or the owner wrote.
