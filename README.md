# Skills from jasperhaynes.com

Claude skills I use myself, cleaned up so you can copy them. A skill is a text file with
instructions that Claude reads when a task fits.

| Skill | What it does | WAF* |
|---|---|---|
| [tweedehands-verkopen](skills/tweedehands-verkopen/SKILL.md) | Turns a few photos into a second-hand ad on Marktplaats or Tweakers: looks up a price, writes the ad in Dutch, shows you the draft, places it after your OK | 10/10 |

*\* Wife acceptance factor. Not a scientific measurement.*

## What you need

- [Claude Code](https://code.claude.com/docs/en/overview), in the terminal or the desktop app
- The Claude in Chrome extension, connected
- Your own Marktplaats (or Tweakers) account, signed in in Chrome

## Install

Copy the skill folder into your personal skills folder:

| System | Folder |
|---|---|
| Mac, Linux | `~/.claude/skills/tweedehands-verkopen/` |
| Windows | `%USERPROFILE%\.claude\skills\tweedehands-verkopen\` |

Then start a new Claude Code session, attach your photos and type something like
"zet dit op Marktplaats" or "put this on Marktplaats".

## Good to know

- It asks for your OK on the draft before it places anything, and picks the free ad option.
- The ad goes out under your account, so read the draft. Check sizes and labels yourself: Claude
  can only read what is sharp in the photo.
- It clicks through the normal Marktplaats and Tweakers forms. When those sites change, a step can
  stop working. Check that automated posting fits the terms of the site you use.
- Not affiliated with Anthropic, Marktplaats or Tweakers.

## Licence

[MIT](LICENSE)
