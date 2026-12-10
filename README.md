# Clickjacking CTF — Player Tutorial

**Flag format:** `itc266{...}`

## 1. Get the lab

```bash
git clone <repo-url>
cd clickjacking_ctf
```

## 2. Build and run it

```bash
docker-compose build
docker-compose up
```

This starts three services:

| Service    | URL                      | What it is                                   |
|------------|--------------------------|-----------------------------------------------|
| Target     | http://localhost:8080    | The app you're attacking                      |
| Your pages | http://localhost:9000    | Serves files from the `attacker/` folder      |
| Admin bot  | http://localhost:8081    | A logged-in "admin" that will visit your page |

## 3. Your target

Open **http://localhost:8080/settings**.

This is the admin settings page for an app called VaultNotes. There's a button on it that only an admin is allowed to click. You are not an admin — you have no way to log in as one. But the real admin does, and the admin bot will visit any page you give it.

Your goal: get the real admin to click that button for you, without realizing it.

## 4. Build your page

Edit `attacker/exploit.html` (served at `http://localhost:9000/exploit.html`) in an IDE like VS Code. It's a blank starter page — everything after this is up to you.

A couple of tools that might help:

- `attacker/debug.html` (at `http://localhost:9000/debug.html`) — a visual aid showing exactly where the admin bot will click.
- The admin bot's page, `http://localhost:8081`, explains exactly how it behaves: window size, where it clicks, and how many times.

## 5. Send your page to the admin

Once you're ready, go to `http://localhost:8081` and submit the path to your page (e.g. `/exploit.html`). The bot will open it and interact with it the way it says it will.

## 6. Check your result

If your attack worked, the result will be posted at:

**http://localhost:8080/flag**

If you get a 404, nothing's happened yet — go back and try again. There is a time limit after a successful attack, so if you wait too long you'll need to resend your page to the bot.

## Hints (expand if stuck)

<details>
<summary>Hint 1</summary>

Open the target page's response headers (DevTools → Network tab). Is there anything that normally stops a page from being loaded inside an `<iframe>`?
</details>

<details>
<summary>Hint 2</summary>

An invisible `<iframe>` can be stacked exactly on top of a decoy element. If the real button lines up under something you want the victim to click, their click goes to the iframe underneath instead.
</details>

<details>
<summary>Hint 3</summary>

Use `debug.html` to see exactly where the bot's click will land, and adjust your iframe until the real button sits there.
</details>
