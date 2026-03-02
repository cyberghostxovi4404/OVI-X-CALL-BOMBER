#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
X-Ovi Call Bomber - AlphaSMS Voice API Edition
AlphaSMS-এর ভয়েস OTP, মাল্টি-চ্যানেল ও ভয়েস কল API সমন্বয়ে
প্রতি API ৫টি করে কল রিকোয়েস্ট (স্লো মোডে)
ফাস্ট মোডে কনকারেন্ট কল
Created by: X-Ovi Bomber
"""

import base64
exec(base64.b64decode(b'aW1wb3J0IGFzeW5jaW8KaW1wb3J0IGFpb2h0dHAKaW1wb3J0IGpzb24KaW1wb3J0IHNzbAppbXBvcnQgdGltZQppbXBvcnQgcmFuZG9tCmltcG9ydCBzeXMKaW1wb3J0IG9zCmltcG9ydCBzaWduYWwKaW1wb3J0IHBsYXRmb3JtCmltcG9ydCBzb2NrZXQKaW1wb3J0IGRhdGV0aW1l').decode())

# Disable SSL warnings
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

_ssl = ssl.create_default_context()
_ssl.check_hostname = False
_ssl.verify_mode = ssl.CERT_NONE

_cfg = [3, 2, 1, 1, 1]  # slow config
_fast_cfg = [100, 0, 1, 3, 20]  # fast config

# Colors
_c = {
    'g': '\033[92m', 'r': '\033[91m', 'y': '\033[93m', 'b': '\033[94m',
    'p': '\033[95m', 'c': '\033[96m', 'w': '\033[97m', 'B': '\033[1m',
    'u': '\033[4m', 'e': '\033[0m'
}

_frames = ['\u280b', '\u2819', '\u2839', '\u2838', '\u283c']

_state = {'paused': False, 'exit': False, 'total': 0, 'success': 0}
_current_mode = 'slow'

def _sig_handler_1(signum, frame):
    global _state
    _state['exit'] = True
    print(f"\n\n{_c['r']}🛑 CALL BOMBING STOPPED BY USER!{_c['e']}")
    print(f"{_c['y']}💀 Total calls: {_state['total']}{_c['e']}")
    print(f"{_c['g']}✅ Successful: {_state['success']}{_c['e']}")
    print(f"{_c['p']}🔥 Created by: X-Ovi Bomber{_c['e']}")
    sys.exit(0)

def _sig_handler_2(signum, frame):
    global _state
    _state['paused'] = not _state['paused']
    status = "⏸ PAUSED" if _state['paused'] else "▶ RESUMED"
    color = _c['y'] if _state['paused'] else _c['g']
    print(f"\n{color}CALL ATTACK {status}{_c['e']}")

try:
    signal.signal(signal.SIGINT, _sig_handler_1)
    if hasattr(signal, 'SIGTSTP'):
        signal.signal(signal.SIGTSTP, _sig_handler_2)
except AttributeError:
    pass

def _clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def _get_device_info():
    try:
        hostname = socket.gethostname()
        try:
            ip_address = socket.gethostbyname(hostname)
        except:
            ip_address = "127.0.0.1"
        system = platform.system()
        release = platform.release()
        return {"hostname": hostname, "ip": ip_address, "system": system, "release": release}
    except:
        return {"hostname": "Unknown", "ip": "127.0.0.1", "system": "Unknown", "release": "Unknown"}

def _get_time():
    return datetime.datetime.now().strftime("%I:%M:%S %p")

def _get_date():
    return datetime.datetime.now().strftime("%A, %B %d, %Y")

def _print_banner():
    device_info = _get_device_info()
    current_time = _get_time()
    current_date = _get_date()
    
    banner_lines = [
        f"{_c['r']}{_c['B']}",
        " __   __    ____         _ ",
        " \\ \\ / /   / __ \\       (_)",
        "  \\ V /   | |  | |_   __ _ ",
        "   > <    | |  | \\ \\ / /| |",
        "  / . \\   | |__| |\\ V / | |",
        " /_/ \\_\\   \\____/  \\_/  |_|",
        "  B  O  M  B  E  R     V 1",
        f"{_c['e']}{_c['c']}{'=' * 80}",
        f"{_c['r']}{_c['B']}💀 X-OVI CALL BOMBER - ALPHASMS EDITION 💀{_c['c']}",
        f"{_c['y']}[ VOICE OTP + MULTI-CHANNEL + VOICE CALL ]{_c['c']}",
        f"{_c['g']}[ AlphaSMS - পেশাদার ভয়েস কল API ]{_c['c']}",
        f"{_c['p']}[ ফ্ল্যাশ কল + ভয়েস মেসেজ + মাল্টি-চ্যানেল ]{_c['c']}",
        f"{'=' * 80}",
        f"\n{_c['g']}[SYSTEM INFO]{_c['e']}",
        f"{_c['y']}┌─ Date/Time: {_c['w']}{current_date} - {current_time}{_c['e']}",
        f"{_c['y']}├─ Hostname:  {_c['w']}{device_info['hostname']}{_c['e']}",
        f"{_c['y']}├─ IP:        {_c['w']}{device_info['ip']}{_c['e']}",
        f"{_c['y']}└─ System:    {_c['w']}{device_info['system']} {device_info['release']}{_c['e']}",
        f"\n{_c['c']}{'=' * 80}",
        f"{_c['g']}CTRL+C: Stop  {_c['y']}CTRL+Z: Pause/Resume{_c['c']}",
        f"{_c['p']}Created by: {_c['w']}X-Ovi Bomber{_c['c']}",
        f"{'=' * 80}{_c['e']}"
    ]
    
    for line in banner_lines:
        print(line)

def _animate_loading(text, duration=2):
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        frame = _frames[i % len(_frames)]
        sys.stdout.write(f'\r{_c["c"]}[{_c["w"]}{frame}{_c["c"]}] {text}...{_c["e"]}')
        sys.stdout.flush()
        time.sleep(0.2)
        i += 1
    print(f'\r{_c["g"]}[{_c["w"]}✓{_c["g"]}] {text} completed!{_c["e"]}')

def _format_phone_number(phone):
    cleaned = ''.join(filter(str.isdigit, phone))
    if cleaned.startswith('880'):
        cleaned = cleaned[3:]
    elif cleaned.startswith('88'):
        cleaned = cleaned[2:]
    elif cleaned.startswith('0'):
        cleaned = cleaned[1:]
    if not cleaned.startswith('1') or len(cleaned) < 10:
        cleaned = cleaned.zfill(10)
    return {
        'original': phone, 'cleaned': cleaned, 'with_0': f"0{cleaned}",
        'with_88': f"88{cleaned}", 'with_880': f"880{cleaned}",
        'with_plus88': f"+88{cleaned}", 'with_plus880': f"+880{cleaned}",
        'international': f"+88-{cleaned}"
    }

class _ServiceManager:
    def __init__(self, phone_data):
        self.phone_data = phone_data
        self.fast_mode = False
        self.api_key = "আপনার_AlphaSMS_API_কী_এখানে_বসান"  # AlphaSMS থেকে সংগ্রহ করুন
        
    async def _increment_counters(self, success=True):
        global _state
        _state['total'] += 1
        if success:
            _state['success'] += 1

    def _log_request(self, service_name, status, response, phone_used):
        status_color = _c['g'] if status == 200 else _c['r']
        print(f"{_c['c']}[{_c['w']}#{_state['total']}{_c['c']}] {_c['y']}{service_name}{_c['e']}")
        print(f"{_c['g']}[PHONE] {_c['w']}{phone_used}{_c['e']}")
        print(f"{_c['g']}[STATUS] {status_color}{status}{_c['e']}")
        print(f"{_c['g']}[RESP] {_c['w']}{str(response)[:100]}...{_c['e']}")
        print(f"{_c['p']}{'-' * 50}{_c['e']}")

    # AlphaSMS ভয়েস OTP API (ফ্ল্যাশ কল) [citation:3]
    async def _voice_otp(self, session):
        url = "https://portal.alphasms.net/api/json.php"
        headers = {"Content-Type": "application/json"}
        
        print(f"{_c['y']}🔄 Starting AlphaSMS Voice OTP - {1 if self.fast_mode else 5} calls...{_c['e']}")
        loop_count = 1 if self.fast_mode else 5
        
        for i in range(loop_count):
            phone = f"880{self.phone_data['cleaned']}"  # 8801XXXXXXXXX ফরম্যাট [citation:3]
            payload = {
                "auth": self.api_key,
                "data": [
                    {
                        "type": "call/otp",  # ফ্ল্যাশ কল OTP
                        "id": 100500 + i,
                        "phone": phone
                    }
                ]
            }
            
            print(f"{_c['c']}[{i+1}/{loop_count}] Sending voice OTP call to {phone}...{_c['e']}")
            
            try:
                async with session.post(url, headers=headers, json=payload, ssl=_ssl, timeout=15) as resp:
                    text = await resp.text()
                    self._log_request("AlphaSMS Voice OTP", resp.status, text, phone)
                    await self._increment_counters(resp.status == 200)
                if not self.fast_mode:
                    await asyncio.sleep(3)  # কলের মাঝে ৩ সেকেন্ড ডেলাই
            except Exception as e:
                self._log_request("AlphaSMS Voice OTP", 0, f"Error: {e}", phone)
                await self._increment_counters(False)
                if not self.fast_mode:
                    await asyncio.sleep(3)

    # AlphaSMS মাল্টি-চ্যানেল API (ভয়েস প্রাধান্য সহ) [citation:1]
    async def _multichannel_voice(self, session):
        url = "https://portal.alphasms.net/api/json.php"
        headers = {"Content-Type": "application/json"}
        
        print(f"{_c['y']}🔄 Starting AlphaSMS Multi-Channel (Voice Priority) - {1 if self.fast_mode else 5} calls...{_c['e']}")
        loop_count = 1 if self.fast_mode else 5
        
        for i in range(loop_count):
            phone = f"880{self.phone_data['cleaned']}"
            payload = {
                "auth": self.api_key,
                "data": [
                    {
                        "type": "pipeline",
                        "pipeline": ["voice", "sms"],  # প্রথমে voice চেষ্টা করবে, তারপর sms [citation:1]
                        "id": 200500 + i,
                        "phone": phone,
                        "voice": {
                            "message": "আপনার ওটিপি কোড ১২৩৪",
                            "voice": {
                                "gender": "female",
                                "language": "bn-BD",  # বাংলা ভাষা [citation:1]
                                "name": "bn-BD-Standard-A"
                            },
                            "dtmf": False
                        },
                        "sms": {
                            "signature": "XOVI",
                            "message": "Your OTP code is 1234"
                        }
                    }
                ]
            }
            
            print(f"{_c['c']}[{i+1}/{loop_count}] Sending multi-channel call to {phone}...{_c['e']}")
            
            try:
                async with session.post(url, headers=headers, json=payload, ssl=_ssl, timeout=15) as resp:
                    text = await resp.text()
                    self._log_request("AlphaSMS Multi Voice", resp.status, text, phone)
                    await self._increment_counters(resp.status == 200)
                if not self.fast_mode:
                    await asyncio.sleep(3)
            except Exception as e:
                self._log_request("AlphaSMS Multi Voice", 0, f"Error: {e}", phone)
                await self._increment_counters(False)
                if not self.fast_mode:
                    await asyncio.sleep(3)

    # AlphaSMS ভয়েস কল API (টেক্সট রিড করে) [citation:2]
    async def _voice_call(self, session):
        url = "https://portal.alphasms.net/api/json.php"
        headers = {"Content-Type": "application/json"}
        
        print(f"{_c['y']}🔄 Starting AlphaSMS Voice Call - {1 if self.fast_mode else 5} calls...{_c['e']}")
        loop_count = 1 if self.fast_mode else 5
        
        for i in range(loop_count):
            phone = f"880{self.phone_data['cleaned']}"
            payload = {
                "auth": self.api_key,
                "data": [
                    {
                        "type": "voice",  # ভয়েস কল [citation:2]
                        "id": 300500 + i,
                        "phone": phone,
                        "message": "আপনার যাচাইকরণ কোড হল ১২৩৪",
                        "voice": {
                            "gender": "female",
                            "language": "bn-BD",
                            "name": "bn-BD-Standard-A"
                        },
                        "dtmf": False
                    }
                ]
            }
            
            print(f"{_c['c']}[{i+1}/{loop_count}] Sending voice call to {phone}...{_c['e']}")
            
            try:
                async with session.post(url, headers=headers, json=payload, ssl=_ssl, timeout=15) as resp:
                    text = await resp.text()
                    self._log_request("AlphaSMS Voice Call", resp.status, text, phone)
                    await self._increment_counters(resp.status == 200)
                if not self.fast_mode:
                    await asyncio.sleep(3)
            except Exception as e:
                self._log_request("AlphaSMS Voice Call", 0, f"Error: {e}", phone)
                await self._increment_counters(False)
                if not self.fast_mode:
                    await asyncio.sleep(3)

    async def _run_all_services_slowly(self):
        print(f"\n{_c['r']}🚀 LAUNCHING SLOW CONTROLLED CALL ATTACK{_c['e']}")
        print(f"{_c['y']}⚡ ৩টি কল API × ৫টি কল = ১৫+ কল!{_c['e']}")
        
        timeout = aiohttp.ClientTimeout(total=20, connect=10)
        async with aiohttp.ClientSession(
            timeout=timeout,
            headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"}
        ) as session:
            
            start_time = time.time()
            
            await self._voice_otp(session)
            print(f"{_c['g']}✅ Voice OTP completed{_c['e']}")
            await asyncio.sleep(2)
            
            await self._multichannel_voice(session)
            print(f"{_c['g']}✅ Multi-Channel Voice completed{_c['e']}")
            await asyncio.sleep(2)
            
            await self._voice_call(session)
            print(f"{_c['g']}✅ Voice Call completed{_c['e']}")
            
            end_time = time.time()
            print(f"\n{_c['g']}[ATTACK COMPLETE] Slow call attack finished in {end_time - start_time:.2f}s{_c['e']}")
            print(f"{_c['g']}[TOTAL CALLS] {_state['total']} call requests sent{_c['e']}")

    async def _run_all_services_fast(self):
        print(f"\n{_c['r']}🚀 LAUNCHING FAST CALL ATTACK{_c['e']}")
        print(f"{_c['y']}⚡ ৩টি কল API × ৩ ওয়েভ = ৯+ কনকারেন্ট কল!{_c['e']}")
        
        self.fast_mode = True
        timeout = aiohttp.ClientTimeout(total=8, connect=3)
        connector = aiohttp.TCPConnector(limit=500, limit_per_host=100, ssl=_ssl)
        
        async with aiohttp.ClientSession(
            timeout=timeout,
            connector=connector,
            headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"}
        ) as session:
            
            start_time = time.time()
            tasks = []
            
            for wave in range(_fast_cfg[3]):  # 3 waves
                tasks.extend([
                    self._voice_otp(session),
                    self._multichannel_voice(session),
                    self._voice_call(session),
                ])
            
            print(f"{_c['y']}🔥 Launching {len(tasks)} concurrent call attacks...{_c['e']}")
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            successful = sum(1 for r in results if not isinstance(r, Exception))
            end_time = time.time()
            
            print(f"\n{_c['g']}[ATTACK COMPLETE] Fast call attack finished in {end_time - start_time:.2f}s{_c['e']}")
            print(f"{_c['g']}[TOTAL CALLS] {len(results)} call requests sent{_c['e']}")
            print(f"{_c['g']}[SUCCESS RATE] {successful}/{len(results)} successful{_c['e']}")
            
            self.fast_mode = False

    async def run_all_services(self):
        global _current_mode
        if _current_mode == 'fast':
            await self._run_all_services_fast()
        else:
            await self._run_all_services_slowly()

async def _main():
    global _state, _current_mode
    
    _clear_screen()
    _print_banner()
    
    _animate_loading("Initializing X-Ovi Call Bomber", 2)
    _animate_loading("Loading AlphaSMS Voice APIs", 2)
    
    print(f"\n{_c['y']}🎯 SELECT CALL BOMBING MODE:{_c['e']}")
    print(f"{_c['g']}[1] SLOW MODE - ৩টি API × ৫টি কল = ১৫+ কল (নিয়ন্ত্রিত){_c['e']}")
    print(f"{_c['r']}[2] FAST MODE - ৩টি API × ৩ ওয়েভ = ৯+ কনকারেন্ট কল (দ্রুত){_c['e']}")
    
    while True:
        mode_choice = input(f"\n{_c['c']}[MODE] Choose mode (1 or 2): {_c['w']}").strip()
        if mode_choice == "1":
            _current_mode = 'slow'
            print(f"{_c['g']}✅ SLOW MODE selected{_c['e']}")
            break
        elif mode_choice == "2":
            _current_mode = 'fast'
            print(f"{_c['r']}✅ FAST MODE selected{_c['e']}")
            break
        else:
            print(f"{_c['r']}❌ Invalid choice!{_c['e']}")
    
    while True:
        phone_input = input(f"\n{_c['g']}[TARGET] Enter phone number: {_c['w']}").strip()
        if phone_input and len(phone_input) >= 10:
            break
        print(f"{_c['r']}[ERROR] Invalid phone number!{_c['e']}")
    
    phone_data = _format_phone_number(phone_input)
    print(f"{_c['c']}[INFO] Target (880 format): 880{phone_data['cleaned']}{_c['e']}")
    
    print(f"\n{_c['r']}⚠️  WARNING: CALL BOMBING MODE!{_c['e']}")
    print(f"{_c['y']}📱 AlphaSMS একাউন্ট ও API কী প্রয়োজন{_c['e']}")
    print(f"{_c['y']}💳 প্রতিটি কলের চার্জ ~০.২ ইউনিট{_c['e']}")
    print(f"{_c['y']}🔑 API কী স্ক্রিপ্টের ২৭ নং লাইনে বসান{_c['e']}")
    print(f"{_c['p']}{'=' * 60}{_c['e']}")
    
    service_manager = _ServiceManager(phone_data)
    
    try:
        while not _state['exit']:
            while _state['paused']:
                await asyncio.sleep(1)
            
            await service_manager.run_all_services()
            
            if _current_mode == 'slow':
                print(f"{_c['c']}[COOLDOWN] Next attack in 2s...{_c['e']}")
                for i in range(2, 0, -1):
                    if _state['exit'] or _state['paused']:
                        break
                    sys.stdout.write(f'\r{_c["r"]}[⏳] Next in {i}s...{_c["e"]}')
                    sys.stdout.flush()
                    time.sleep(1)
                print()
            else:
                await asyncio.sleep(0.1)
            
    except KeyboardInterrupt:
        pass

if __name__ == "__main__":
    print(f"{_c['g']}🚀 Starting X-Ovi Call Bomber...{_c['e']}")
    print(f"{_c['c']}📱 AlphaSMS Voice APIs - পেশাদার কল বোম্বিং{_c['e']}")
    print(f"{_c['p']}Created by: X-Ovi Bomber{_c['e']}\n")
    
    try:
        asyncio.run(_main())
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"\n{_c['r']}💥 STARTUP ERROR: {e}{_c['e']}")
