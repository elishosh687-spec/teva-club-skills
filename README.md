# הסקילים של טבע קלאב ל-Claude Code

## התקנה (פעם אחת)
1. חשבון גיטהאב שקיבל גישה לריפו הזה.
2. בטרמינל: `gh auth login` ואחריו `gh auth setup-git` (כדי שקלוד יוכל למשוך עדכונים בלי לשאול סיסמה).
3. ב-Claude Code:
   ```
   /plugin marketplace add elishosh687-spec/teva-club-skills
   /plugin install teva-club-copy@teva-club
   ```
4. עדכון אוטומטי: `/plugin`, לשונית Marketplaces, בוחרים teva-club ומדליקים auto-update.
   מעכשיו כל גרסה חדשה מגיעה לבד, בפתיחת סשן חדש.
   בלי מפתח SSH לגיטהאב: מגדירים פעם אחת את המשתנה `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1`.

## שימוש
כותבים לקלוד מה צריך, למשל "תכתוב מייל לחברי המועדון על פתיחת הקורס בפרחי באך". הוראות מלאות בתוך
`plugins/teva-club-copy/skills/teva-club-copy/README-HE.md`.

## פידבק
כשמתקנים טקסט שהסקיל כתב, קלוד מציע לשלוח פתק פידבק (מה נכתב, מה תוקן ולמה). הפתקים נאספים כאן כ-Issues
עם התווית feedback, ומהם מדייקים את הסקיל בגרסה הבאה.
