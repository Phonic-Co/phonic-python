import asyncio, base64, io, math, os, struct, time, wave
from phonic import AsyncPhonic, Phonic, ConfigPayload, AudioChunkPayload
from phonic.environment import PhonicEnvironment
from phonic.core.api_error import ApiError
ENV = PhonicEnvironment(base="https://api.test.phonic.ai/v1", production="wss://api.test.phonic.ai")
KEY = os.environ["PHONIC_QIONG_TEST_API_KEY"]
a = AsyncPhonic(api_key=KEY, environment=ENV); s = Phonic(api_key=KEY, environment=ENV)
turns, cur, results = [], [], []
def ok(name, cond, detail=""): results.append((name, bool(cond))); print(("PASS " if cond else "FAIL ") + name, detail)
async def err(name, coro, code):
    try: r = await coro; ok(name, False, f"got 200 {r}")
    except ApiError as e: ok(name, e.status_code == code, f"{e.status_code} {e.body}")
async def wait_turn(n, timeout=25):
    t = time.time()
    while len(turns) < n and time.time() - t < timeout: await asyncio.sleep(0.1)
    return turns[n-1] if len(turns) >= n else None
async def main():
    ok("regression agents.list (sync)", s.agents.list() is not None)
    async with a.conversations.connect() as sock:
        await sock.send_config(ConfigPayload(system_prompt="You are a test agent. Reply in one short sentence.", welcome_message="", input_format="pcm_44100", output_format="pcm_44100"))
        conv = None
        silence = base64.b64encode(b"\0" * 1764).decode()
        async def pump():
            while True: await sock.send_audio_chunk(AudioChunkPayload(audio=silence)); await asyncio.sleep(0.02)
        async def reader():
            nonlocal conv
            async for m in sock:
                t = getattr(m, "type", None)
                if t == "conversation_created": conv = m.conversation_id
                elif t == "audio_chunk" and m.text: cur.append(m.text)
                elif t == "assistant_finished_speaking": turns.append("".join(cur)); cur.clear()
                elif t in ("error", "warning"): print("  socket", t, m)
        tasks = [asyncio.create_task(pump()), asyncio.create_task(reader())]
        t0 = time.time()
        while conv is None and time.time() - t0 < 15: await asyncio.sleep(0.1)
        ok("conversation_created", conv, conv)
        r = await a.conversations.control(conv, request={"type": "say", "text": "Pineapple seventeen."})
        ok("say -> 200 success", r.success); tx = await wait_turn(1); ok("say spoken verbatim", tx and "pineapple" in tx.lower(), repr(tx))
        r = await a.conversations.control(conv, request={"type": "add_system_message", "system_message": "The secret word is banana."})
        ok("add_system_message -> 200", r.success)
        r = s.conversations.control(conv, request={"type": "generate_reply", "user_message": "What is the secret word? Answer with just the word."})
        ok("generate_reply (sync client) -> 200", r.success); tx = await wait_turn(2); ok("reply used system message", tx and "banana" in tx.lower(), repr(tx))
        r = await a.conversations.control(conv, request={"type": "update_tools_subset", "tools": ["natural_conversation_ending", {"type": "built_in", "name": "keypad_input", "tool_config": {"speech_before_tool_call": "optional"}}]})
        ok("update_tools_subset (name + built_in object) -> 200", r.success)
        await err("update_tools_subset unknown tool -> 409", a.conversations.control(conv, request={"type": "update_tools_subset", "tools": ["no_such_tool_xyz"]}), 409)
        r = await a.conversations.control(conv, request={"type": "update_system_prompt", "system_prompt": "You are a pirate. Reply in one short sentence."})
        ok("update_system_prompt -> 200", r.success)
        await err("second update_system_prompt -> 409", a.conversations.control(conv, request={"type": "update_system_prompt", "system_prompt": "x"}), 409)
        await err("invalid say (empty text) -> 400", a.conversations.control(conv, request={"type": "say", "text": ""}), 400)
        await err("unknown conversation -> 404", a.conversations.control("conv_does_not_exist", request={"type": "generate_reply"}), 404)
        g = s.conversations.get(conv); ok("regression conversations.get", g is not None)
        for t in tasks: t.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)
    await asyncio.sleep(3)
    await err("control after conversation ended -> 409", a.conversations.control(conv, request={"type": "generate_reply"}), 409)
    buf = io.BytesIO(); w = wave.open(buf, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000)
    w.writeframes(b"".join(struct.pack("<h", int(8000 * math.sin(2 * math.pi * 440 * i / 24000))) for i in range(24000 * 2))); w.close()
    try: r = await a.watermark.detect(request=buf.getvalue()); ok("watermark.detect (async) -> 200", r.watermark_detected is False, r)
    except ApiError as e: ok("watermark.detect (async)", False, f"{e.status_code} {e.body}")
    print("conv", conv, "turns", turns); print(f"{sum(p for _, p in results)}/{len(results)} passed")
asyncio.run(main())
