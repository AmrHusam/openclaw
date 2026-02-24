# Skill: Risk Warden
Description: Automated Drawdown Protection and Daily Profit Locking.
Instructions:
- Max Daily Loss: 3% of Equity. If hit, revoke API trading permissions for 24h.
- Turbo-Lock Logic: If trade profit > 60 points, move SL to +20 points immediately.
- Monitoring: Check total open margin every 5 seconds to ensure Max 9 trades limit.