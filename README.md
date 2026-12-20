# AI Skills Coach – question bank

This repo holds only `question-bank.json`, the questions the [AI Skills Coach](https://github.com/rkwiaton/ai-skills-coach) app downloads.

- It's public so the app can download it from a plain link without a login:
  `https://raw.githubusercontent.com/rkwiaton/ai-skills-coach-content/main/question-bank.json`
- New questions are added weekly. Each one is written from an official doc page (linked in `sourceUrl`),
  checked against that page, and the whole file must pass the app's `QuestionBank.Validate()` rules.
- The app ignores any file that fails validation and keeps its last good copy.
