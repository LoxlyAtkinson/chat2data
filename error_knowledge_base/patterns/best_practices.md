

## ERR-20250930-082802: Data Sources - Folder Scanning
**Problem:** No progress indicator visible during folder scan
**Solution:** Need to add: with st.spinner('Scanning folder...'): ...
**Lesson:** Always provide visual feedback for operations >1 second
