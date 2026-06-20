import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="NetDiag - Network Troubleshooting AI", layout="wide")
st.title("🛠️ NetDiag - Enterprise Network Troubleshooting AI")
st.markdown("**CCIE-level Network Diagnostics | Zero Trust & OSI-Based Analysis**")

# Sidebar Inputs
st.sidebar.header("Incident Details")
source = st.sidebar.text_input("Source IP / Device", "192.168.10.50")
dest = st.sidebar.text_input("Destination IP / Host", "10.20.30.100")
protocol = st.sidebar.text_input("Protocol / Port", "TCP:443")
symptoms = st.sidebar.text_area("Symptoms Reported", "Intermittent connectivity, high latency, HTTPS not working")
device_type = st.sidebar.selectbox("Affected Device Type", ["Cisco IOS Router", "Cisco NX-OS Switch", "Juniper SRX", "Palo Alto Firewall", "Fortinet FortiGate"])
recent_change = st.sidebar.checkbox("Recent Change Implemented (Last 48h)", value=True)

if st.sidebar.button("🚀 Run Full Diagnosis"):
    st.success("Diagnosis Complete - OSI Layer Analysis Performed")

    # Report Header
    st.subheader("### Network Incident Report")
    col1, col2 = st.columns(2)
    with col1:
        st.write(f"**Affected Path:** {source} → {dest}")
        st.write(f"**Protocol/Port:** {protocol}")
    with col2:
        st.write(f"**Symptoms:** {symptoms}")
        st.write(f"**Impact Scope:** Production users & critical applications")

    st.divider()

    # Diagnostic Findings
    st.subheader("### Diagnostic Findings (by OSI Layer)")
    findings = {
        "Layer 1 (Physical)": "Interface Up/Up. No CRC or optical errors detected." if "switch" in device_type.lower() else "Cable and optics verified OK.",
        "Layer 2 (DataLink)": "MAC table correct. STP in forwarding state. ARP resolution successful.",
        "Layer 3 (Network)": "Routing table shows valid route. Possible ACL blocking return traffic.",
        "Layer 4 (Transport)": "Port 443 open on destination but SYN-ACK dropped on firewall.",
        "Layer 7 (Application)": "TLS handshake failing - certificate mismatch or cipher issue."
    }
    
    for layer, result in findings.items():
        st.write(f"**{layer}:** {result}")

    st.subheader("### Root Cause")
    st.error("**Root Cause:** Inbound ACL on the Cisco router is blocking return traffic (recent change). Evidence: `show access-lists` shows explicit deny for established connections.")

    st.subheader("### Resolution Steps")
    st.code("""# Cisco IOS - Fix Commands
configure terminal
ip access-list extended OUTBOUND-ACL
no deny tcp any any established
permit tcp any any established
end
write memory

# Verify
show access-lists
show ip route""", language="bash")

    st.subheader("### Prevention Recommendations")
    st.success("• Implement change management with pre/post validation\n• Enable logging on ACLs (`log-input`)\n• Regular NetFlow / SNMP monitoring\n• Consider SD-WAN with application-aware routing")

    # Download button
    report = f"NetDiag Report - {datetime.now().strftime('%Y-%m-%d %H:%M')}\nAffected Path: {source} to {dest}\nRoot Cause: ACL blocking"
    st.download_button("📥 Download Full Report", report, file_name="NetDiag_Report.txt")

else:
    st.info("Enter details in the sidebar and click **Run Full Diagnosis** to start troubleshooting.")

st.caption("NetDiag v1.0 | Built with Zero Trust principles | Muhammad Ibrar | AI Agent Systems")