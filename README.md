# Skills from jasperhaynes.com

Claude skills I use myself, cleaned up so you can copy them. A skill is a text file with
instructions that Claude reads when a task fits.

| Skill | What it does |
|---|---|
| [tweedehands-verkopen](skills/tweedehands-verkopen/SKILL.md) | Turns a few photos into a second-hand ad on Marktplaats or Tweakers: looks up a price, writes the ad in Dutch, shows you the draft, places it after your OK |
| [tweedehands-bijwerken](skills/tweedehands-bijwerken/SKILL.md) | Looks after ads that are already online: reads views, bids and chats, proposes per ad to leave, edit, extend, repost or remove it, and does that after your OK. Needs `tweedehands-verkopen` next to it |

## What you need

- [Claude Code](https://code.claude.com/docs/en/overview), in the terminal or the desktop app
- The Claude in Chrome extension, connected
- Your own Marktplaats (or Tweakers) account, signed in in Chrome
- Python, only for the script in `tweedehands-bijwerken` that finds your old photos

## Install

Copy the skill folders you want into your personal skills folder:

| System | Folder |
|---|---|
| Mac, Linux | `~/.claude/skills/<skill name>/` |
| Windows | `%USERPROFILE%\.claude\skills\<skill name>\` |

Then start a new Claude Code session, attach your photos and type something like
"zet dit op Marktplaats" or "put this on Marktplaats". For ads you already have: "loop mijn
Marktplaats-advertenties na".

## Good to know

- It asks for your OK on the draft before it places anything, and picks the free ad option.
- Reposting deletes the old ad for good, with its views, saves and bids. It tells you so first.
- The photo script reads the Claude Code chats on your own computer and sends nothing anywhere.
- The ad goes out under your account, so read the draft. Check sizes and labels yourself: Claude
  can only read what is sharp in the photo.
- It clicks through the normal Marktplaats and Tweakers forms. When those sites change, a step can
  stop working. Check that automated posting fits the terms of the site you use.
- Not affiliated with Anthropic, Marktplaats or Tweakers.

## Licence

[MIT](LICENSE)
