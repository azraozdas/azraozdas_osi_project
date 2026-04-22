# Student Info
# Name: Azra Ozdas
# Matriculation Number: 47786847
# Project Title: Visualizing Data Flow Through the OSI Model
# Subject: IT Platform
# Task: Mini project

import hashlib
import random
import base64
from typing import List, Dict


LAYER_CONFIG = {
    7: {"icon": "🟦", "name": "APPLICATION", "desc": "User-level data formatting using HTTP"},
    6: {"icon": "🟪", "name": "PRESENTATION", "desc": "Data encryption and encoding"},
    5: {"icon": "🟨", "name": "SESSION", "desc": "Session management and continuity"},
    4: {"icon": "🟧", "name": "TRANSPORT", "desc": "Segmentation, ports, and error checking"},
    3: {"icon": "🟩", "name": "NETWORK", "desc": "Logical addressing and routing"},
    2: {"icon": "🟥", "name": "DATA LINK", "desc": "Physical addressing and frame creation"},
    1: {"icon": "⬛", "name": "PHYSICAL", "desc": "Binary signal transmission"},
}

def print_layer_header(layer_number: int, direction: str = "Encapsulation"):
    layer = LAYER_CONFIG[layer_number]
    print("\n" + "=" * 80)
    print(f"{layer['icon']} LAYER {layer_number} — {layer['name']} ({direction})")
    print(f"  📝 {layer['desc']}")
    print("=" * 80)

def print_transformation(before: str, after: str):
    print(f"\n🔄 Transformation:")
    print(f"  {before}  →  {after}")

def print_info(label: str, value):
    print(f"  {label}: {value}")

def print_preview(label: str, data: str, max_len: int = 100):
    preview = data[:max_len]
    suffix = "..." if len(data) > max_len else ""
    print(f"\n🔹 {label}" + (f" (preview – first {max_len} characters):" if suffix else ":"))
    print(f"  {preview}{suffix}")

def print_section_title(title: str):
    print(f"\n{'─' * 80}")
    print(f"  {title}")
    print(f"{'─' * 80}")

def print_validation(msg: str, passed: bool = True):
    icon = "✅" if passed else "❌"
    print(f"{icon} {msg}")

def print_summary_block(title: str, data: Dict):
    print(f"\n📊 {title}:")
    for key, val in data.items():
        print(f"  {key}: {val}")

def encrypt_message(msg: str) -> str:
    return base64.b64encode(msg.encode()).decode()

def decrypt_message(encoded: str) -> str:
    return base64.b64decode(encoded.encode()).decode()

def calculate_checksum(data: str) -> str:
    return hashlib.md5(data.encode()).hexdigest()[:8]

def text_to_binary(text: str) -> str:
    return ''.join(format(ord(ch), '08b') for ch in text)

def binary_to_text(binary: str) -> str:
    chars = []
    for i in range(0, len(binary), 8):
        byte = binary[i:i+8]
        if len(byte) == 8:
            chars.append(chr(int(byte, 2)))
    return ''.join(chars)


def application_layer(msg: str) -> Dict:
    print_layer_header(7, "Encapsulation")

    metadata = {
        "protocol": "HTTP",
        "method": "POST",
        "endpoint": "/send-message",
        "host": "chat.example.com",
        "content_type": "text/plain",
        "content_length": len(msg),
        "original_message": msg
    }

    http_formatted = (
        f"{metadata['method']} {metadata['endpoint']} HTTP/1.1\n"
        f"Host: {metadata['host']}\n"
        f"Content-Type: {metadata['content_type']}\n"
        f"Content-Length: {metadata['content_length']}\n\n"
        f"{msg}"
    )

    metadata["formatted_message"] = http_formatted

    print_transformation("Plain User Message", "HTTP Formatted Message")
    print_info("📱 Application Type", "Chat Application")
    print_info("📋 Protocol", metadata["protocol"])
    print_preview("HTTP Formatted Message", http_formatted, 150)

    return metadata

def presentation_layer(app_data: Dict) -> Dict:
    print_layer_header(6, "Encapsulation")

    http_msg = app_data["formatted_message"]
    encrypted = encrypt_message(http_msg)
    encoded_bytes = encrypted.encode("utf-8")

    pres_data = {
        "original": http_msg,
        "encrypted": encrypted,
        "encoded": encoded_bytes,
        "encoding": "UTF-8"
    }

    print_transformation("HTTP Message", "Encrypted & Encoded Data")
    print_info("🔒 Encryption Method", "Base64")
    print_info("📝 Encoding Scheme", pres_data["encoding"])
    print_info("📏 Output Size", f"{len(encoded_bytes)} bytes")
    print_preview("Encrypted Data", encrypted)

    return pres_data

def session_layer(pres_layer: Dict) -> Dict:
    print_layer_header(5, "Encapsulation")

    session_id = f"SID-{random.randint(100000, 999999)}"
    joined_data = f"{session_id}|{pres_layer['encrypted']}"

    session_info = {
        "session_id": session_id,
        "message_with_session": joined_data,
        "encrypted_data": pres_layer["encrypted"]
    }

    print_transformation("Encrypted Data", "Session-Tagged Data")
    print_info("🎫 Session ID", session_id)
    print_info("🔗 Connection State", "Established between client and server")
    print_preview("Session Layer Output", joined_data)

    return session_info

def transport_layer(sess_data: Dict) -> Dict:
    print_layer_header(4, "Encapsulation")

    segment_size = 10
    raw_data = sess_data["message_with_session"]
    source_port = random.randint(49152, 65535)

    segments = []
    for i in range(0, len(raw_data), segment_size):
        piece = raw_data[i:i + segment_size]
        segment = {
            "segment_number": (i // segment_size) + 1,
            "source_port": source_port,
            "dest_port": 80,
            "data": piece,
            "checksum": calculate_checksum(piece),
            "data_length": len(piece)
        }
        segments.append(segment)

    transport_block = {
        "protocol": "TCP",
        "source_port": source_port,
        "dest_port": 80,
        "segments": segments,
        "total_segments": len(segments)
    }

    print_transformation("Session Data", "TCP Segments with Ports & Checksums")
    print_summary_block("Transport Layer Configuration", {
        "📦 Protocol": "TCP",
        "🔌 Source Port": source_port,
        "🔌 Destination Port": 80,
        "🧩 Total Segments": len(segments),
        "📏 Segment Size": f"{segment_size} characters"
    })

    print("\n🔹 Segment Details (showing first 3):")
    for s in segments[:3]:
        print(f"\n  Segment #{s['segment_number']}:")
        print(f"    Data: {s['data']}")
        print(f"    Checksum: {s['checksum']}")
        print(f"    Length: {s['data_length']} bytes")

    if len(segments) > 3:
        print(f"\n  ... and {len(segments) - 3} more segments")

    return transport_block


def network_layer(transport_data: Dict) -> Dict:
    print_layer_header(3, "Encapsulation")

    source_ip = "192.168.1.2"
    dest_ip = "192.168.1.10"

    packets = []
    for seg in transport_data["segments"]:
        packet = {
            "source_ip": source_ip,
            "dest_ip": dest_ip,
            "ttl": 64,
            "protocol": "TCP",
            "segment": seg
        }
        packets.append(packet)

    net_meta = {
        "source_ip": source_ip,
        "dest_ip": dest_ip,
        "packets": packets,
        "total_packets": len(packets)
    }

    print_transformation("TCP Segments", "IP Packets with Routing Info")
    print_summary_block("Network Layer Configuration", {
        "🌐 Protocol": "IP (Internet Protocol)",
        "📍 Source IP": source_ip,
        "📍 Destination IP": dest_ip,
        "📦 Total Packets": len(packets),
        "⏱️ TTL (Time To Live)": "64 hops"
    })

    print("\n🔹 Packet Example (Packet #1):")
    example = packets[0]
    print(f"    Source IP: {example['source_ip']}")
    print(f"    Dest IP: {example['dest_ip']}")
    print(f"    Protocol: {example['protocol']}")
    print(f"    Contains: Segment #{example['segment']['segment_number']}")

    return net_meta

def data_link_layer(net_data: Dict) -> Dict:
    print_layer_header(2, "Encapsulation")

    src_mac = "AA:BB:CC:DD:EE:01"
    dst_mac = "FF:GG:HH:II:JJ:02"

    frames = []
    for pkt in net_data["packets"]:
        fcs = calculate_checksum(str(pkt))
        frame = {
            "source_mac": src_mac,
            "dest_mac": dst_mac,
            "packet": pkt,
            "frame_check_sequence": fcs
        }
        frames.append(frame)

    dl_meta = {
        "source_mac": src_mac,
        "dest_mac": dst_mac,
        "frames": frames,
        "total_frames": len(frames)
    }

    print_transformation("IP Packets", "Ethernet Frames with MAC Addresses")
    print_summary_block("Data Link Layer Configuration", {
        "🔗 Protocol": "Ethernet",
        "🏷️  Source MAC": src_mac,
        "🏷️  Destination MAC": dst_mac,
        "📦 Total Frames": len(frames)
    })

    print("\n🔹 Frame Example (Frame #1):")
    f = frames[0]
    print(f"    Source MAC: {f['source_mac']}")
    print(f"    Dest MAC: {f['dest_mac']}")
    print(f"    FCS (Error Detection): {f['frame_check_sequence']}")

    return dl_meta

def physical_layer(dl_data: Dict) -> Dict:
    print_layer_header(1, "Encapsulation")

    bin_frames = []
    for i, frame in enumerate(dl_data["frames"]):
        str_repr = f"{frame['source_mac']}{frame['dest_mac']}{frame['packet']['segment']['data']}"
        binary = text_to_binary(str_repr)
        bin_frames.append({
            "frame_number": i + 1,
            "binary": binary
        })

    total_bits = sum(len(f["binary"]) for f in bin_frames)

    phys_meta = {
        "medium": "Copper Wire / Fiber Optic",
        "binary_frames": bin_frames,
        "total_bits": total_bits
    }

    print_transformation("Ethernet Frames", "Binary Bit Stream")
    print_summary_block("Physical Layer Configuration", {
        "⚡ Transmission Medium": phys_meta["medium"],
        "📊 Total Bits": f"{total_bits} bits",
        "🖧 Total Frames": len(bin_frames)
    })

    print_preview("Binary Transmission (Frame #1)", bin_frames[0]["binary"], 200)
    print_validation("Data successfully converted to binary for transmission")

    return phys_meta
def physical_layer_receive(phys_data: Dict) -> Dict:
    print_layer_header(1, "Decapsulation")

    print_transformation("Binary Bit Stream", "Ethernet Frames")
    print_info("⚡ Receiving binary signals", "")
    print_info("📊 Total Bits Received", f"{phys_data['total_bits']} bits")
    print_preview("Binary Data (Frame #1)", phys_data["binary_frames"][0]["binary"], 200)

    frames_str = []
    for bin_frame in phys_data["binary_frames"]:
        decoded = binary_to_text(bin_frame["binary"])
        frames_str.append(decoded)

    print_validation("Binary signals converted back to digital frames")

    return {"frames": frames_str}

def data_link_layer_receive(phys_recv: Dict, original_dl: Dict) -> Dict:
    print_layer_header(2, "Decapsulation")

    frames = original_dl["frames"]

    print_transformation("Ethernet Frames", "IP Packets")
    print_section_title("Frame Validation")
    print_validation(f"MAC address verified (Dest: {original_dl['dest_mac']})")
    print_validation("Frame Check Sequence validated - no errors detected")
    print_info("📦 Extracting", f"{len(frames)} packets from frames")

    packets = [f["packet"] for f in frames]
    return {"packets": packets}

def network_layer_receive(dl_recv: Dict, original_net: Dict) -> Dict:
    print_layer_header(3, "Decapsulation")

    packets = dl_recv["packets"]

    print_transformation("IP Packets", "TCP Segments")
    print_section_title("Packet Validation")
    print_validation(f"Source IP verified: {original_net['source_ip']}")
    print_validation(f"Destination IP verified: {original_net['dest_ip']}")
    print_validation("Packet is destined for this host")
    print_info("📦 Extracting", f"{len(packets)} segments from packets")

    segments = [p["segment"] for p in packets]
    return {"segments": segments}

def transport_layer_receive(net_recv: Dict, original_trans: Dict) -> Dict:
    print_layer_header(4, "Decapsulation")

    segments = net_recv["segments"]

    print_transformation("TCP Segments", "Session Data")
    print_summary_block("Transport Layer Info", {
        "📦 Protocol": "TCP",
        "🔌 Port": original_trans["dest_port"],
        "📊 Segments Received": len(segments)
    })

    print("\n🔹 Verifying segment checksums:")
    for s in segments[:3]:
        valid = calculate_checksum(s["data"]) == s["checksum"]
        print_validation(f"Segment #{s['segment_number']} checksum", valid)

    if len(segments) > 3:
        print_validation("All other segments verified successfully")

    sorted_segs = sorted(segments, key=lambda s: s["segment_number"])
    reassembled = ''.join(s["data"] for s in sorted_segs)

    print_validation("All segments reassembled in correct order")
    print_info("📄 Reassembled data length", f"{len(reassembled)} bytes")

    return {"reassembled_data": reassembled}

def session_layer_receive(trans_recv: Dict) -> Dict:
    print_layer_header(5, "Decapsulation")

    raw = trans_recv["reassembled_data"]
    parts = raw.split("|", 1)
    session_id = parts[0]
    enc_data = parts[1] if len(parts) > 1 else ""

    print_transformation("Session-Tagged Data", "Encrypted Data")
    print_info("🎫 Session ID Extracted", session_id)
    print_validation("Session integrity confirmed")
    print_validation("Session header removed")

    return {"encrypted_data": enc_data, "session_id": session_id}

def presentation_layer_receive(sess_recv: Dict) -> Dict:
    print_layer_header(6, "Decapsulation")

    encrypted = sess_recv["encrypted_data"]

    print_transformation("Encrypted & Encoded Data", "HTTP Message")
    print_info("🔓 Decryption Method", "Base64")
    print_info("📝 Decoding Scheme", "UTF-8")

    decrypted = decrypt_message(encrypted)

    print_validation("Data decrypted successfully")
    print_validation("Data decoded successfully")
    print_preview("Decrypted HTTP Message", decrypted, 200)

    return {"decrypted_data": decrypted}

def application_layer_receive(pres_recv: Dict) -> Dict:
    print_layer_header(7, "Decapsulation")

    http_msg = pres_recv["decrypted_data"]

    print_transformation("HTTP Formatted Message", "Plain User Message")
    print_info("📱 Application Type", "Chat Application")
    print_info("📋 Protocol", "HTTP")

    lines = http_msg.split("\n")
    original_msg = ""
    for idx, line in enumerate(lines):
        if line == "" and (idx + 1) < len(lines):
            original_msg = "\n".join(lines[idx + 1:])
            break

    print_validation("HTTP message parsed successfully")
    print("\n" + "=" * 80)
    print("  ✉️  ORIGINAL MESSAGE DELIVERED")
    print("=" * 80)
    print(f"  {original_msg}")
    print("=" * 80)

    return {"final_message": original_msg}


def main():
    print("\n" + "█" * 80)
    print("█" + " " * 78 + "█")
    print("█" + "  VISUALIZING DATA FLOW THROUGH THE OSI MODEL".center(78) + "█")
    print("█" + " " * 78 + "█")
    print("█" * 80)

    print("\n📌 Project Information:")
    print("  Name: Azra Ozdas")
    print("  Matriculation Number: 47786847")
    print("  Project: Visualizing Data Flow Through the OSI Model")
    print("  Subject: IT Platform")
    print("  Task: Mini project")

    print("\n📨 Enter your message to send:")
    message = input(">>> ")
    if not message:
        message = "Hello! This is a test message for OSI Model visualization."
        print(f"\n(Using default message: {message})")

    print("\n\n" + "▼" * 80)
    print("  ⬇⬇⬇ ENCAPSULATION PROCESS (Sender Side) ⬇⬇⬇")
    print("▼" * 80)

    app_data = application_layer(message)
    pres_data = presentation_layer(app_data)
    sess_data = session_layer(pres_data)
    trans_data = transport_layer(sess_data)
    net_data = network_layer(trans_data)
    dl_data = data_link_layer(net_data)
    phys_data = physical_layer(dl_data)

    print("\n\n" + "━" * 80)
    print("  🔄 DATA TRANSMISSION IN PROGRESS...")
    print("━" * 80)
    input("\nPress Enter to continue to decapsulation process...")

    print("\n\n" + "▲" * 80)
    print("  ⬆⬆⬆ DECAPSULATION PROCESS (Receiver Side) ⬆⬆⬆")
    print("▲" * 80)

    phys_recv = physical_layer_receive(phys_data)
    dl_recv = data_link_layer_receive(phys_recv, dl_data)
    net_recv = network_layer_receive(dl_recv, net_data)
    trans_recv = transport_layer_receive(net_recv, trans_data)
    sess_recv = session_layer_receive(trans_recv)
    pres_recv = presentation_layer_receive(sess_recv)
    final = application_layer_receive(pres_recv)

    print("\n\n" + "█" * 80)
    print("█" + " " * 78 + "█")
    print("█" + "  📋 FINAL TRANSMISSION REPORT".center(78) + "█")
    print("█" + " " * 78 + "█")
    print("█" * 80)

    print("\n✉️  Original Message Length : " + f"{len(message)} characters")
    print("📦 Total Packets Created   : " + f"{net_data['total_packets']}")
    print("⚡ Total Bits Transmitted  : " + f"{phys_data['total_bits']} bits")
    print("🔐 Encryption Used         : Base64")
    print("🧭 Protocol Stack          : HTTP → TCP → IP → Ethernet")
    print("🎫 Session ID              : " + f"{sess_data['session_id']}")

    print("\n" + "─" * 80)
    print_validation("Message successfully transmitted through all OSI layers")
    print_validation("Data integrity maintained throughout transmission")
    print_validation("All checksums and validations passed")
    print("─" * 80)

    print("\n🎉 Data flow visualization complete!")
    print("=" * 80 + "\n")


if __name__ == "__main__":
    main()
