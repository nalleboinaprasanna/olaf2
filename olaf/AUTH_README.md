# 🔐 Authentication System - OLAF Platform

## Features

✅ **Beautiful Black Gradient Login Page**
- Animated black gradient background
- Modern, interactive UI design
- Smooth transitions and animations
- Responsive layout

✅ **Complete Authentication System**
- User registration with validation
- Secure password hashing (SHA256)
- Session management
- User data persistence (JSON)

✅ **Security Features**
- Password strength validation
- Email format validation
- Username uniqueness check
- Secure password storage (hashed)

## Files Structure

```
olaf/
├── auth.py           # Authentication logic & user management
├── login_page.py     # Beautiful login/signup UI
├── app.py            # Main app (integrated with auth)
└── users.json        # User database (auto-created)
```

## How It Works

### 1. **Authentication Flow**
- User visits the app → Login page appears
- User can toggle between Login and Sign Up
- After successful login → Main app is accessible
- Session persists until logout

### 2. **Registration**
- Username (min 3 characters)
- Email (validated format)
- Password (min 6 characters)
- Password confirmation
- Terms & Conditions agreement

### 3. **Login**
- Username and password required
- Remember me option
- Secure authentication
- Session creation

### 4. **Session Management**
- User info stored in `st.session_state`
- Persistent across page reloads
- Logout clears session

## Usage

### First Time Setup
1. Run the app: `streamlit run app.py`
2. Click "Sign Up" to create an account
3. Fill in the registration form
4. Click "SIGN UP"
5. Switch to "Login" and sign in

### Login
1. Enter username and password
2. Optionally check "Remember me"
3. Click "LOGIN"
4. Access the main OLAF platform

### Logout
- Click the "🚪 Logout" button in the top right
- Session is cleared
- Redirected to login page

## Security Notes

⚠️ **Important Security Information:**

1. **Password Hashing**: Passwords are hashed using SHA256 before storage
2. **No Plain Text**: Passwords are never stored in plain text
3. **Local Storage**: User data is stored in `users.json` (local file)
4. **Session-Based**: Authentication uses Streamlit session state

### For Production Use:
- Consider using a proper database (PostgreSQL, MongoDB)
- Implement stronger password hashing (bcrypt, argon2)
- Add password reset functionality
- Implement email verification
- Add rate limiting for login attempts
- Use environment variables for sensitive data
- Consider OAuth integration (Google, GitHub)

## Customization

### Change Password Requirements
Edit `auth.py`:
```python
if len(password) < 6:  # Change minimum length
    return False, "Password must be at least 6 characters!"
```

### Change Username Requirements
Edit `auth.py`:
```python
if len(username) < 3:  # Change minimum length
    return False, "Username must be at least 3 characters!"
```

### Customize Login Page Colors
Edit `login_page.py` in the `apply_login_styles()` function:
- Background gradient colors
- Button colors
- Text colors
- Border colors

## Troubleshooting

### "users.json not found" error
- The file is auto-created on first run
- Ensure write permissions in the directory

### Login not working
- Check username and password are correct
- Verify `users.json` exists and has valid data
- Check console for error messages

### Session not persisting
- Streamlit sessions reset on server restart
- Use "Remember me" for better UX (future enhancement)

## Example User Data Structure

```json
{
  "username": {
    "email": "user@example.com",
    "password_hash": "hashed_password_here",
    "created_at": "2024-01-01T12:00:00",
    "last_login": "2024-01-01T12:30:00"
  }
}
```

## Future Enhancements

- [ ] Password reset functionality
- [ ] Email verification
- [ ] Two-factor authentication (2FA)
- [ ] OAuth integration (Google, GitHub)
- [ ] User profile management
- [ ] Activity logging
- [ ] Admin panel
- [ ] Remember me functionality (cookies)
- [ ] Password strength indicator
- [ ] Account recovery options

---

**Built with ❤️ for OLAF Platform**
