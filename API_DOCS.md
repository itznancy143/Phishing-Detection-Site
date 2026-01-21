# Phishing Detection System - API Documentation

## Authentication

All protected endpoints require the user to be logged in. The application uses Flask sessions for authentication.

### Login
```
POST /login
Content-Type: application/json

{
    "username": "string",
    "password": "string"
}

Response:
{
    "success": boolean,
    "message": "string"
}
```

### Register
```
POST /register
Content-Type: application/json

{
    "username": "string",
    "email": "string@example.com",
    "password": "string",
    "confirm_password": "string"
}

Response:
{
    "success": boolean,
    "message": "string"
}
```

### Logout
```
GET /logout

Clears session and redirects to login page.
```

## Analysis Endpoints

### Analyze URL or Email
```
POST /analyze
Content-Type: application/json
Authorization: Required (session)

{
    "input": "string (URL or email content)",
    "type": "url" | "email"
}

Response:
{
    "success": boolean,
    "data": {
        "risk_score": number (0-100),
        "classification": "SAFE" | "SUSPICIOUS" | "DANGEROUS",
        "findings": [
            "string",
            "string"
        ],
        "probability": number (0-1),
        "confidence": number (0-1)
    }
}
```

### Get Analysis History
```
GET /history
Authorization: Required (session)

Response:
{
    "success": boolean,
    "data": [
        {
            "id": number,
            "input_text": "string",
            "analysis_type": "url" | "email",
            "risk_score": number,
            "classification": "string",
            "created_at": "YYYY-MM-DD HH:MM:SS"
        }
    ]
}
```

### Clear Analysis History
```
POST /clear-history
Authorization: Required (session)

Response:
{
    "success": boolean,
    "message": "string"
}
```

### Get User Information
```
GET /user-info
Authorization: Required (session)

Response:
{
    "success": boolean,
    "data": {
        "username": "string",
        "email": "string",
        "joined": "YYYY-MM-DD",
        "total_analyses": number
    }
}
```

## Risk Classification

- **SAFE (0-33%)**: No obvious phishing indicators
- **SUSPICIOUS (34-66%)**: Some suspicious characteristics
- **DANGEROUS (67-100%)**: Strong indicators of phishing

## Feature Extraction Details

### URL Features
1. `has_https` - Whether URL uses HTTPS protocol
2. `has_ip` - Whether URL contains IP address
3. `domain_length` - Length of the domain
4. `has_at_symbol` - Presence of @ symbol
5. `has_suspicious_tld` - Suspicious top-level domain
6. `subdomain_count` - Number of subdomains
7. `suspicious_domain` - Typosquatting detection
8. `url_length` - Total URL length
9. `special_chars_count` - Count of special characters
10. `has_nonstandard_port` - Non-standard port detection

### Email Features
1. `has_urgent_language` - Urgency tactics detected
2. `suspicious_keyword_count` - Count of suspicious keywords
3. `generic_greeting` - Generic greeting usage
4. `avg_word_length` - Average word length
5. `has_links` - Presence of hyperlinks
6. `asks_for_sensitive_info` - Sensitive info requests
7. `mentions_attachment` - Attachment mentions
8. `content_length` - Length of email content
9. `exclamation_count` - Count of exclamation marks
10. `question_count` - Count of question marks

## Error Handling

### Common Errors

**400 Bad Request**
- Missing required fields
- Invalid input format
- Unsupported analysis type

**401 Unauthorized**
- User not logged in
- Invalid credentials
- Session expired

**404 Not Found**
- Invalid endpoint
- Resource not found

**500 Internal Server Error**
- Server error occurred
- Contact administrator

## Rate Limiting

Currently, there is no rate limiting implemented. For production, consider implementing:
- Per-user API limits
- IP-based rate limiting
- Exponential backoff for retries

## Examples

### Analyze URL
```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "input": "https://example.com/login",
    "type": "url"
  }'
```

### Analyze Email
```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "input": "Dear User, please verify your account immediately. Click here to confirm...",
    "type": "email"
  }'
```

## Data Privacy

- Analyzed data is stored in the user's analysis history
- Users can clear their history anytime
- No data is shared with third parties
- Database is stored locally
