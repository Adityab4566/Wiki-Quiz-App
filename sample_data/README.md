# 📊 Sample Data

This folder contains test URLs and expected output formats for the Wiki Quiz App.

## 📁 Files

- **`test_urls.txt`** - Curated Wikipedia URLs across different categories for testing
- **`expected_output_format.json`** - Example API response structure
- **`README.md`** - This documentation

## 🧪 Quick Test

Try these sample URLs in the app:

**Science & Technology:**
- https://en.wikipedia.org/wiki/Artificial_intelligence
- https://en.wikipedia.org/wiki/Solar_System

**History:**
- https://en.wikipedia.org/wiki/World_War_II
- https://en.wikipedia.org/wiki/Ancient_Rome

**Biography:**
- https://en.wikipedia.org/wiki/Albert_Einstein
- https://en.wikipedia.org/wiki/Leonardo_da_Vinci

## ✅ Expected Behavior

- **Successful Generation**: Returns quiz data matching `expected_output_format.json`
- **Caching**: Subsequent requests for same URL are faster (cached article data)
- **Error Handling**: Invalid URLs return appropriate error messages
- **Database Storage**: All generated quizzes appear in Past Quizzes tab

## ⚡ Performance Notes

- Quiz generation: 10-30 seconds depending on article length
- Longer articles are truncated to stay within AI token limits
- System handles concurrent requests gracefully