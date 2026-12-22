# Presentation script: Double Ratchet Chat

Group 5: Trần Nhật Uy, Nguyễn Hoài Anh, Đặng Minh Hoàng. The talk is 15 minutes. Slides: `deliverables/slides/slides.pdf`; the appendix is not presented.

| Block | Speaker | Slides | Time | Words |
|:--|:--|:--|:--|--:|
| Opening | Đặng Minh Hoàng | 0.1–0.3 | 0:45 | 135 |
| Part 1: The problem | Nguyễn Hoài Anh | 1.1a–1.3 | 3:20 | 464 |
| Part 2: The journey (start) | Trần Nhật Uy | 2.1–2.6 | 3:50 | 402 |
| Part 2 (end) and Part 3: The final solution | Đặng Minh Hoàng | 2.7a–3.5 | 6:55 | 821 |
| **Total** | | | **14:50** | **1822** |

Plain text is spoken. Cues in [brackets] are actions, not spoken. The slide number is the page in the merged deck. Generated from `part3_hoang.md`, `part1_hoai-anh.md` and `part2_uy.md` by `build_full_script.py`: edit those files, not this one.

## Opening: Đặng Minh Hoàng (0:45)


### 0.1 Title

<p class="meta">0:15 · slide 1</p>


Good afternoon, we are Uy, Hoài Anh and Hoàng from group 5, and we're here to present about the Bonus Lab about End-to-end encryption with Double Ratchet.


### 0.2 Who did what

<p class="meta">0:20 · slide 2</p>


This is our contribution table. We split the work by function. Uy built the certificates and the session initialization, Hoài Anh took care of the key chains, and I did sending, receiving and the government copy. And we as per the lab specification, we come clean with using AI in help in us in the planning, coding, testing, and presenting. Yes we used AI to create this slide as well as give the first skeleton for the script.


### 0.3 This talk in three parts

<p class="meta">0:10 · slide 3</p>


Hoài Anh sets up the problem, Uy and I tell the journey of our lab development, and I end with our design.  So, Hoai Anh, it's time for your part.


<p class="div">[click] divider, slide 4: nothing to say</p>


## Part 1: The problem: Nguyễn Hoài Anh (3:20)


### 1.1a Chatting through a server we do not trust

<p class="meta">0:25 · slide 5</p>


Imagine Alice and Bob chatting through a server they do not trust. The server can read, change, replay, or redirect messages. End-to-end encryption means only their phones hold the keys, so the server sees ciphertext. But secrecy is not enough: each message must also reveal if it has been changed.


### 1.1b One key for every message?

<p class="meta">0:25 · slide 6</p>


We assume a phone could be hacked, exposing every key on it at that moment. With one fixed key, a single theft could expose the whole conversation, past and future. So we need a new key for every message, derived on the phones and never sent.


### 1.1c What is a ratchet?

<p class="meta">0:25 · slide 7</p>


A ratchet moves forward but not backward. Here, a one-way function called a KDF derives the next chain key from the current one. Each step also produces a message key. Knowing a later key should not let an attacker work backwards to earlier keys.


### 1.1d Symmetric ratchet: forward secrecy

<p class="meta">0:25 · slide 8</p>


This gives forward secrecy: if a key is stolen now, old messages remain protected, as long as old keys were deleted. But the attacker can use the current chain key to calculate future keys. We need a way to recover after a break-in.


### 1.1e DH ratchet: break-in recovery

<p class="meta">0:25 · slide 9</p>


Diffie–Hellman lets two phones agree on a shared secret over an open network without sending it. When a phone replies with a new ratchet key pair, the new secret is mixed into the root key and starts fresh chains. An attacker without that new private key is locked out again: this is break-in recovery.


### 1.1f Both together: the Double Ratchet

<p class="meta">0:20 · slide 10</p>


The Double Ratchet combines these mechanisms. The symmetric ratchet advances for every message, replacing the old chain key for forward secrecy. The DH ratchet advances when a new key arrives, creating a new root key and chains for break-in recovery. Together, they keep keys moving forward in two ways.


### 1.1g What our client must do

<p class="meta">0:15 · slide 11</p>


Our client must keep messages secret and detect changes, while providing forward secrecy and break-in recovery. There is a twist in this lab: the government must also be able to read every message without either user’s private keys. Since message keys change but are never sent, both phones must derive the same key at the same step.


### 1.3 What we had to decide before coding

<p class="meta">0:40 · slide 12</p>


Before coding, we recorded our choices. For each contact, we keep our and their ratchet keys, a root key, and sending and receiving chain keys. We derive the starting root key from the certificate keys; the first sender then makes a new key pair and performs a root step. Our root KDF uses HKDF, and the chain KDF uses separate labels for the message key and next chain key. The receiver ratchets when the header key differs from the last key received. For government access, each message gets a fresh pair, and its message key is encrypted for the government. We wrote these decisions down before implementation. Uy will now walk through these steps, starting with the journey to the solution.


<p class="div">[click] divider, slide 13: nothing to say</p>


## Part 2: The journey (start): Trần Nhật Uy (3:50)


### 2.1 How we worked

<p class="meta">0:30 · slide 14</p>


Before writing code, we set five habits so all our evidence is real. [point to the bullets] We planned our versions first, worked on one branch per task, and merged with merge commits so the git log keeps our true history. Every prompt became a file, every decision went into our decision log, and we can rerun experiments on any old version.


### 2.2 Version map

<p class="meta">0:40 · slide 15</p>


Here is our version map, from `v0` to `v3`. [point to the arrows] Each numbered arrow is one step slide. We tagged `v2.2` after the fact because our experiments ran on it, showing the state between steps 4 and 5. Two things changed from our original plan: we hit a dead end at step 3 [point to the dashed box], and we skipped the planned one-way-chain `v2`. Let's walk through these steps, starting with our first version.


<p class="div">[click] divider, slide 16: nothing to say</p>


### 2.3 Our first version (v1)

<p class="meta">0:40 · slide 17</p>


This is our real first working code, tag v1. [point to the code] I asked Gemini what the certificate methods needed, then wrote them myself. `generate_certificate` creates our ElGamal key pair, stores it in `self._identity`, and returns only the username and public key. `receive_certificate` checks the CA signature on `str(certificate)`. Session setup is in v1 too. Three tests pass; the other fifteen still crash.


### 2.4 Certificates and the session start (v0 → v1)

<p class="meta">0:40 · slides 18–19</p>


Getting to v1 was not smooth at first. Test 6 checks the exact error text, and both phones must derive the same root key. When I asked Gemini to review my code, it caught a typo, `isistance`, and a missing exclamation mark in `"Tampering detected!"`. Then a second review caught mismatched key names between certificates and session setup. [click] [point to the terminal images] Once we aligned them, passing tests moved from zero at v0 to three at v1.


<p class="div">[click] divider, slide 20: nothing to say</p>


### 2.5 The two KDF chains (v1 → v2)

<p class="meta">0:40 · slide 21</p>


Arrow two on the map was Hoài Anh's step: building both KDF chains using only `lib.py`. Hoài Anh asked ChatGPT how `KDF_RK` and `KDF_CK` work. We used `"1"` for the message key, `"2"` for the next chain key, and matched our `hkdf` argument order. [point to the terminal image] Honestly, v2 still passed only three tests, because nothing called these KDFs yet, and they had no `self`.


<p class="div">[click] divider, slide 22: nothing to say</p>


### 2.6 A dead end, then `gov_wrap` (v2 → v2.1)

<p class="meta">0:40 · slide 23</p>


Arrow three began with a dead end. [point to Before the repo] Before our repo existed, AI had written a short `gov_wrap` for us. While planning, we decided not to use it and to write it again from scratch. [point to We did] Hoàng rebuilt it from the handout by asking questions, with a fresh key pair for each message. The code was short, but our goal was the journey, not the result. Hoàng will now take over from step 4, where his sending and receiving code comes in.


<p class="div">[click] divider, slide 24: nothing to say</p>


## Part 2 (end) and Part 3: The final solution: Đặng Minh Hoàng (6:55)


### 2.7a How I started sending and receiving (v2.1 → v2.2)

<p class="meta">0:20 · slide 25</p>


From here on, the code is mine: sending and receiving. Before writing a line, I read the Signal spec again and asked Claude to list what a client does to send and to receive. I wrote those steps as comments first, then filled in the code.


### 2.7b The AI's experiment crashed, and why

<p class="meta">0:25 · slide 26</p>


To test sending alone, I asked for an experiment, and got nine checks: far more than I could follow. I asked for something short. When Claude ran it, it crashed: it never created Alice's certificate, so Alice had no private key to start the session. One line fixed it.


### 2.7c The short experiment finds our bug

<p class="meta">0:15 · slide 27</p>


[point to the error] Then the short script found my own bug: KeyError, bob. I had written "if name in conns", so a session was only created when one already existed. On the first message there was none, so it crashed.


### 2.7d Fix 1: the missing "not"

<p class="meta">0:06 · slide 28</p>


[point to the fix] Adding one word, "not", fixed that.


### 2.7e Bug 2: AttributeError

<p class="meta">0:08 · slide 29</p>


Then a second error: I read the chain key with a dot, like an object, but each contact's state is a dictionary.


### 2.7f Fix 2: square brackets

<p class="meta">0:06 · slide 30</p>


So it needs square brackets. [point to the output] After that, Alice's header has all five fields: sending works.


<p class="div">[click] divider, slide 31: nothing to say</p>


### 2.8a The government cannot read the message (v2.1 → v2.2)

<p class="meta">0:10 · slide 32</p>


[point to the error] Next, the government could not read anything. Its key was sixty-four bytes, and AES takes at most thirty-two.


### 2.8b What the AI said, and why we did not just accept it

<p class="meta">0:23 · slide 33</p>


I asked AI about this and it blamed my hex call, which turns the key into text twice as long. I was not convinced because the library says the plaintext is a string. So I asked, are you sure? It showed me the function body: bytes pass straight through.


### 2.8c Fixed: the government reads `hello bob`

<p class="meta">0:12 · slide 34</p>


[point to the fix] So I sent the raw key to fix this just like the AI said. [point to the output] The government experiment printed hello bob, and we were at twelve of eighteen tests.


<p class="div">[click] divider, slide 35: nothing to say</p>


### 2.9a A conversation breaks at message 3 (v2.2 → v3)

<p class="meta">0:15 · slide 36</p>


Then a real back-and-forth, our conversation experiment. [point to the error] Two messages went through, then Bob's second message in a row failed: MAC check failed. Four more tests broke the same way.


### 2.9b Why: we compared with our own key

<p class="meta">0:20 · slide 37</p>


I asked the AI, and it spotted it: [point to the boxed line] my receiver compared the incoming key with its own key. Two people's keys are never equal, so it ratcheted on every message. The embarrassing part: its earlier plan already said to compare with the last key received. I wrote the wrong one.


### 2.9c Fixed: the conversation works

<p class="meta">0:10 · slide 38</p>


[point to Before / After] Two lines: compare with the last key received, then store it. [point to the output] True, true, true, and all eighteen tests passed.


<p class="div">[click] divider, slide 39: nothing to say</p>


### 2.10 Recap: which version fixed what

<p class="meta">0:25 · slide 40</p>


So here is the whole journey on one page. [point down the columns] Certificates work from v1, the government copy from v2.2, and full conversations only at v3. [point to the row for tests 17 and 18] And one surprise: tests 17 and 18 pass, though we never did the bonus. I will come back to that.


### 2.11 How our prompts changed

<p class="meta">0:35 · slide 41</p>


Looking back, the way we talked to the AI changed. On day one, Uy simply asked it what to do first. By day two, I was pasting in our own tracebacks and asking about one line. And soon I was arguing back, like with that hex call. We stopped asking for plans and started bringing evidence. That brings us to the final design.


<p class="div">[click] divider, slide 42: nothing to say</p>


### 3.1a Sending one message: steps

<p class="meta">0:35 · slide 43</p>


Let me walk you through sending one message. First, my sending chain moves one step. That gives a fresh message key, `mk`, and the old chain key is thrown away, so nobody can go back. Then the government's copy. For this message alone I make a brand-new key pair, combine it with the government's public key, and use the result to lock up `mk`. That locked box is `c_gov`.


### 3.1b Sending one message: data flow

<p class="meta">0:25 · slide 44</p>


[point to header] It all goes into the header, with my ratchet key and a fresh IV. [point to AES-GCM] Only then do I encrypt the text, with the whole header as associated data. So if anyone touches the header, even `c_gov`, decryption fails.


### 3.2a Receiving one message: steps

<p class="meta">0:25 · slide 45</p>


Receiving is the mirror image. If this is Bob's first message, I set up the session from our two certificates. Then I look at the key in the header. Same as last time, `DHr`? Then I just step my receiving chain. [point to the table] And however long we chat, each contact costs just these five values.


### 3.2b Receiving one message: data flow

<p class="meta">0:20 · slide 46</p>


[point to the ratchet] A new key means Bob has replied, so I ratchet: one root step for a new receiving chain, a fresh key pair of my own, and a second root step for my next sending chain.


<p class="div">[click] divider, slide 47: nothing to say</p>


### 3.4a Limit: one forged message breaks the session

<p class="meta">0:19 · slide 48</p>


It is not perfect, and we tested where it breaks. The worst: one forged message can kill a session. [point to line 197] We change the stored keys before checking the message, so a fake ratchet key ruins it and everything after.


### 3.4b Limit: no out-of-order delivery

<p class="meta">0:12 · slide 49</p>


Next, we did not do the bonus. [point to the test] Test 17 is called shuffled, but delivers in order. Send message 2 first, and it fails.


### 3.4c Limit: government access

<p class="meta">0:14 · slide 50</p>


And question 5: Bob never checks `c_gov`, so criminals fill it with junk: Bob reads, the government gets nothing. And one stolen government key opens everyone else's messages.


### 3.4d Open question: undo after a failed check?

<p class="meta">0:15 · slide 51</p>


That leaves our open question. [point to the box] Should Bob undo the key changes when a message fails the check? And if he does, can an attacker then forge messages for free?


### 3.5 Closing

<p class="meta">0:20 · slide 52</p>


Everything we showed is in the appendix: every prompt, the real experiment outputs, and our git log with dates and tags. Thank you for listening, and we are happy to take your questions.
