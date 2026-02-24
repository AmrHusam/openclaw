# Skill: Visual Context Validator
Description: Validates SMC structures using Computer Vision.
Instructions:
- Take a screenshot of the TradingView chart every 1 minute.
- Analyze "Wick vs Body" breaks. 
- Confirm: A BOS is only valid if the candle BODY closes above the previous Pivot High.
- If it's just a "Wick Sweep", label as "Liquidity Grab" and ignore the entry.
استخدم أداة screenshot لمراقبة نافذة TradingView كل 30 ثانية. إذا وجدت خط BOS مرسوماً، تأكد بصرياً من أن جسم الشمعة قد أغلق تماماً فوقه. لا تعتمد على الذيول فقط.