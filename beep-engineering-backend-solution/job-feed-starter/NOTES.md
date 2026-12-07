1. City normalization used case-sensitive alias lookup, so mixed-case cities were inconsistent.
2. Experience parsing selected the last number in a range instead of the minimum.
3. Duplicate detection compared raw text, so case variants were treated as different posts.
4. Normalized city names and compared duplicate identity fields case-insensitively.
5. Parsed the lowest numeric experience value; Fresher and Internship remain zero years.
6. Added search(jobs, city=None, role_contains=None, fresher_only=True).
7. Added GET /jobs with city, q, and fresher_only query parameters.
8. Search results are sorted by posted_on newest first.
9. Added FastAPI and Uvicorn dependencies; original tests and job data were not changed.
