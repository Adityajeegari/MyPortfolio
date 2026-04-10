# Profile Image Setup Instructions

## How to Add Your Profile Picture

1. **Save your profile image** as `profile.jpg` in the `images/` folder
2. **Replace the current placeholder** in `index.html`

## Quick Steps:

### Step 1: Save Your Image
- Copy your profile picture to: `images/profile.jpg`
- Make sure it's named exactly `profile.jpg`

### Step 2: Update HTML
Replace this in `index.html` around line 77:

```html
<div class="hero-image">
    <div class="profile-placeholder">
        <i class="fas fa-user"></i>
        <p class="upload-text">Your Photo Here</p>
    </div>
</div>
```

With this:

```html
<div class="hero-image">
    <img src="images/profile.jpg" alt="Aditya Jeegari" class="profile-img">
</div>
```

### Step 3: Refresh the page
- Your profile picture will appear as a circular image
- It will have hover effects and professional styling

## Image Requirements:
- **Format:** JPG, PNG, or WebP
- **Size:** 300x300px recommended (will be auto-resized)
- **Quality:** High resolution for best results
- **Shape:** Square images work best (will be cropped to circle)

The CSS is already set up for proper styling!