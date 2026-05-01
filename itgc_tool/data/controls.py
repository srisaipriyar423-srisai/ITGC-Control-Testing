"""
ITGC Control Testing Data — User Login System
7 controls across Access Management, Authentication, and Monitoring domains.
"""

CONTROLS = [
    {
        "control_id": "CTL-001",
        "control_name": "Password Complexity Policy",
        "domain": "Access Management",
        "objective": "Enforce password standards to prevent unauthorized access",
        "description": (
            "Minimum 12 characters including uppercase, lowercase, number, and special character. "
            "90-day password expiry enforced. 12-password history maintained to prevent reuse."
        ),
        "control_type": "Preventive",
        "frequency": "Continuous",
        "tod_rating": "EFFECTIVE",
        "tod_evidence": "IT Security Policy v3.2; Active Directory GPO export; AD configuration screenshot",
        "tod_criteria_met": (
            "Password policy fully documented in IT Security Policy v3.2. "
            "Active Directory GPO enforces all complexity requirements. "
            "Configuration aligned to NIST SP 800-63B guidelines."
        ),
        "tod_notes": "Design is comprehensive, current, and no gaps identified.",
        "toe_period": "Jan–Jun 2025",
        "toe_population": 680,
        "toe_sample_size": 30,
        "toe_sampling_method": "Random sampling",
        "toe_procedure": (
            "Export 30 random user accounts from Active Directory. Verify last password change date "
            "is within 90 days. Attempt to set a non-compliant password and confirm rejection. "
            "Check password history count in AD configuration."
        ),
        "toe_exceptions": 0,
        "toe_exception_rate": 0.0,
        "toe_root_cause": "N/A",
        "toe_mgmt_response": "No action required.",
        "toe_rating": "EFFECTIVE",
    },
    {
        "control_id": "CTL-002",
        "control_name": "Account Lockout Policy",
        "domain": "Access Management",
        "objective": "Prevent brute-force attacks via account lockout after failed attempts",
        "description": (
            "Account locks out after 5 consecutive failed login attempts. "
            "Lockout duration: 30 minutes. Administrator manual unlock is available."
        ),
        "control_type": "Preventive",
        "frequency": "Continuous",
        "tod_rating": "PARTIALLY EFFECTIVE",
        "tod_evidence": "AD GPO export; IT Security Policy v3.2 Section 4.2; System configuration screenshot",
        "tod_criteria_met": (
            "Lockout threshold configured correctly at 5 attempts. "
            "GAP: Lockout duration is 15 minutes in system configuration vs 30 minutes stated in policy."
        ),
        "tod_notes": "GAP IDENTIFIED — Lockout duration mismatch between policy (30 min) and AD configuration (15 min).",
        "toe_period": "Jan–Jun 2025",
        "toe_population": 680,
        "toe_sample_size": 25,
        "toe_sampling_method": "Random sampling",
        "toe_procedure": (
            "Select 25 random user accounts. Simulate 5 consecutive failed login attempts and verify "
            "account lockout activates. Measure actual lockout duration. Test administrator manual unlock."
        ),
        "toe_exceptions": 3,
        "toe_exception_rate": 0.12,
        "toe_root_cause": "GPO lockout duration misconfigured as 15 minutes, not 30 minutes as per policy.",
        "toe_mgmt_response": (
            "IT team to update GPO lockout duration to 30 minutes. "
            "Change ticket raised. Target completion: 2025-08-01."
        ),
        "toe_rating": "PARTIALLY EFFECTIVE",
    },
    {
        "control_id": "CTL-003",
        "control_name": "Multi-Factor Authentication (MFA)",
        "domain": "Authentication",
        "objective": "Require second authentication factor to reduce credential compromise risk",
        "description": (
            "All users must use Microsoft Authenticator or SMS OTP for each login. "
            "Administrator accounts require FIDO2 hardware security token."
        ),
        "control_type": "Preventive",
        "frequency": "Per Login",
        "tod_rating": "PARTIALLY EFFECTIVE",
        "tod_evidence": (
            "Azure AD Conditional Access policy; MFA enrollment report dated 2025-06-15; "
            "Admin account list"
        ),
        "tod_criteria_met": (
            "MFA enforced via Azure AD Conditional Access. 98.2% of users enrolled. "
            "GAP: 12 accounts not enrolled in MFA with no documented exception."
        ),
        "tod_notes": "GAP — 12 accounts excluded from MFA Conditional Access policy with no approved exception documentation.",
        "toe_period": "Jan–Jun 2025",
        "toe_population": 680,
        "toe_sample_size": 40,
        "toe_sampling_method": "Risk-based (100% admin accounts)",
        "toe_procedure": (
            "Pull full Azure AD user list. Confirm MFA enrollment status on all sampled accounts. "
            "Test admin FIDO2 hardware token requirement. Identify and review MFA exclusion list."
        ),
        "toe_exceptions": 12,
        "toe_exception_rate": 0.30,
        "toe_root_cause": (
            "12 accounts excluded from Conditional Access policy without CISO approval "
            "or documented justification."
        ),
        "toe_mgmt_response": (
            "IT Security to enroll all 12 accounts or document approved exceptions. "
            "Exception register to be created. 30-day deadline."
        ),
        "toe_rating": "PARTIALLY EFFECTIVE",
    },
    {
        "control_id": "CTL-004",
        "control_name": "Session Timeout",
        "domain": "Authentication",
        "objective": "Terminate idle sessions to prevent unauthorized access from unattended workstations",
        "description": (
            "User sessions timeout after 15 minutes of inactivity across all web and desktop applications. "
            "Re-authentication required to resume."
        ),
        "control_type": "Preventive",
        "frequency": "Continuous",
        "tod_rating": "EFFECTIVE",
        "tod_evidence": (
            "Application configuration export; Session timeout test log; "
            "IT Security Policy v3.2 Section 5.1"
        ),
        "tod_criteria_met": (
            "Session timeout configured at 15 minutes across all applications. "
            "Live test confirmed automatic logout. Configuration matches policy."
        ),
        "tod_notes": "No gaps identified. Design is effective and well-documented.",
        "toe_period": "Jan–Jun 2025",
        "toe_population": 15,
        "toe_sample_size": 15,
        "toe_sampling_method": "Full population (all 15 in-scope applications)",
        "toe_procedure": (
            "Log in to all 15 in-scope applications. Leave each session idle for 15 minutes. "
            "Attempt an action and confirm re-authentication prompt appears. Document each application result."
        ),
        "toe_exceptions": 0,
        "toe_exception_rate": 0.0,
        "toe_root_cause": "N/A",
        "toe_mgmt_response": "No action required.",
        "toe_rating": "EFFECTIVE",
    },
    {
        "control_id": "CTL-005",
        "control_name": "Privileged Access Review",
        "domain": "Access Management",
        "objective": "Ensure privileged accounts are authorized and access remains appropriate",
        "description": (
            "Quarterly review of all administrator accounts performed by IT Manager. "
            "Access removals completed within 5 business days of review."
        ),
        "control_type": "Detective",
        "frequency": "Quarterly",
        "tod_rating": "PARTIALLY EFFECTIVE",
        "tod_evidence": "Access review forms Q1/Q2 2025; IT Manager email confirmation; Admin account extract",
        "tod_criteria_met": (
            "Q1 and Q2 reviews completed. "
            "GAP: Q3 review overdue by 22 days. Q1 review missing IT Manager signature."
        ),
        "tod_notes": (
            "GAP — Q3 access review overdue (22 days). No escalation documented. "
            "Q1 sign-off incomplete."
        ),
        "toe_period": "Jan–Jun 2025",
        "toe_population": 4,
        "toe_sample_size": 4,
        "toe_sampling_method": "Full population (all quarterly reviews)",
        "toe_procedure": (
            "Obtain all quarterly access review sign-off sheets. Verify completion date against due date. "
            "Confirm actioned accounts removed within 5 business days. Trace removals to AD changes."
        ),
        "toe_exceptions": 1,
        "toe_exception_rate": 0.25,
        "toe_root_cause": "Q3 access review not completed (22 days overdue). No escalation process triggered.",
        "toe_mgmt_response": (
            "IT Manager to complete Q3 review by 2025-07-15. Retrospective approval for Q1. "
            "Escalation SOP to be documented."
        ),
        "toe_rating": "PARTIALLY EFFECTIVE",
    },
    {
        "control_id": "CTL-006",
        "control_name": "Failed Login Monitoring & Alerting",
        "domain": "Monitoring",
        "objective": "Detect and alert on unusual login failure patterns indicating potential attacks",
        "description": (
            "SIEM monitors failed login attempts in real-time. Alert triggers after 10+ failures "
            "from a single IP within 1 hour. Security team notified via email and ticketing system."
        ),
        "control_type": "Detective",
        "frequency": "Real-time",
        "tod_rating": "EFFECTIVE",
        "tod_evidence": (
            "SIEM alert rule configuration; Test alert evidence dated 2025-06-20; "
            "6-month alert log; Incident tickets"
        ),
        "tod_criteria_met": (
            "SIEM alert rule active and functional. Alert tested — email and ticket generated within 3 minutes. "
            "6-month alert log reviewed with no gaps."
        ),
        "tod_notes": "Design well-configured. Alert thresholds appropriate. Testing documented.",
        "toe_period": "Jan–Jun 2025",
        "toe_population": 180,
        "toe_sample_size": 25,
        "toe_sampling_method": "Random sampling (daily SIEM logs)",
        "toe_procedure": (
            "Select 25 random days from SIEM alert log. Verify alerts generated for threshold breaches. "
            "Confirm security team response within 4-hour SLA. Review incident ticket completeness."
        ),
        "toe_exceptions": 1,
        "toe_exception_rate": 0.04,
        "toe_root_cause": (
            "Alert on 2025-03-14 acknowledged via email only. "
            "No incident ticket created. Playbook gap identified."
        ),
        "toe_mgmt_response": (
            "SOC to mandate ticketing for all SIEM alerts. "
            "Playbook update in progress. Target completion: 2025-08-15."
        ),
        "toe_rating": "PARTIALLY EFFECTIVE",
    },
    {
        "control_id": "CTL-007",
        "control_name": "Joiner-Mover-Leaver (JML) Process",
        "domain": "Access Management",
        "objective": "Ensure user access is provisioned and revoked timely with employment changes",
        "description": (
            "HR triggers access provisioning/revocation via ServiceNow. "
            "Leavers: access revoked within 24 hours. Joiners: access provisioned per role profile."
        ),
        "control_type": "Preventive",
        "frequency": "Event-driven",
        "tod_rating": "PARTIALLY EFFECTIVE",
        "tod_evidence": (
            "JML Policy v2.1; ServiceNow workflow documentation; "
            "Termination sample test results (n=10)"
        ),
        "tod_criteria_met": (
            "Policy documented. HR–IT integration via ServiceNow confirmed. "
            "GAP: 2 out of 10 termination samples exceeded 24-hour SLA."
        ),
        "tod_notes": (
            "GAP — 20% of termination sample breached SLA. "
            "Root cause: manual HR notification delay. Automation needed."
        ),
        "toe_period": "Jan–Jun 2025",
        "toe_population": 47,
        "toe_sample_size": 10,
        "toe_sampling_method": "Random sampling",
        "toe_procedure": (
            "Obtain termination list for the testing period. Sample 10 leavers randomly. "
            "Verify AD account disable date against HR termination date. "
            "Confirm 24-hour SLA met for each."
        ),
        "toe_exceptions": 2,
        "toe_exception_rate": 0.20,
        "toe_root_cause": (
            "HR manually notifies IT after 1–3 business days. "
            "No automated trigger from HRIS to ServiceNow on termination."
        ),
        "toe_mgmt_response": (
            "HR to provide same-day IT notification for terminations. "
            "ServiceNow automation trigger under review. Target: 2025-09-01."
        ),
        "toe_rating": "PARTIALLY EFFECTIVE",
    },
]
