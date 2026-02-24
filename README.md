# AdRize Media - Digital Media Company Website

A professional website for **AdRize Media**, a leading digital marketing and media company based in India.

## 📋 Project Structure

```
adrise-media/
├── app.py                    # Flask application
├── requirements.txt          # Python dependencies
├── README.md                # Project documentation
├── templates/               # HTML templates
│   ├── index.html          # Homepage
│   ├── about.html          # About page
│   ├── services.html       # Services page
│   └── contact.html        # Contact page
└── static/
    ├── css/
    │   └── style.css       # Main stylesheet
    ├── js/                 # JavaScript files
    └── images/             # Image assets
```

## 🚀 Features

- **Responsive Design**: Mobile-friendly and optimized for all devices
- **Indian-Themed**: Colors, content, and design tailored for Indian market
- **Modern UI/UX**: Clean and professional interface
- **Professional Pages**:
  - Homepage with hero section
  - About Us page
  - Services page with pricing
  - Contact page
- **Interactive Elements**: Smooth animations and hover effects
- **Social Media Integration**: Links to social platforms
- **Performance Optimized**: Fast loading and efficient code

## 🎨 Color Scheme

- **Primary Color**: #FF6B35 (Orange-Red)
- **Secondary Color**: #004E89 (Deep Blue)
- **Accent Color**: #F7931E (Golden Orange)
- **Dark Background**: #1a1a1a
- **Light Background**: #f8f8f8

## 💻 Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Icons**: Font Awesome 6.0
- **Responsive**: CSS Grid & Flexbox

## 🛠️ Installation

1. **Clone or extract the project**:
   ```bash
   cd adrise-media
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Open in browser**:
   Navigate to `http://localhost:5000`

## 📄 Pages Overview

### Homepage (/)
- Hero section with call-to-action
- About section with statistics
- Services showcase
- Why Choose Us section
- Client testimonials
- Call-to-action section
- Footer

### About Us (/about)
- Company story and mission
- Mission & Vision statements
- Team information
- Key highlights

### Services (/services)
- Detailed service descriptions
- Service packages with pricing
- Our process (6-step approach)
- Call-to-action

### Contact Us (/contact)
- Contact information
- Contact form
- Benefits of contacting
- Social media links

## 📱 Responsive Breakpoints

- **Desktop**: 1200px and above
- **Tablet**: 768px to 1199px
- **Mobile**: Below 768px

## 🎯 Key Features for Indian Market

- Support for multiple Indian languages
- Indian rupee pricing (₹)
- Focus on regional platforms
- Cultural relevance in content
- Pan-India reach messaging
- Local support commitment

## 🔧 Customization

To customize the website:

1. **Colors**: Edit CSS variables in `static/css/style.css`
2. **Content**: Modify HTML files in `templates/` folder
3. **Logo**: Replace logo text in navbar
4. **Routes**: Add new routes in `app.py`
5. **Images**: Add images to `static/images/` and reference them

## 📞 Contact Information

Update the following in `templates/contact.html`:
- Phone numbers
- Email addresses
- Physical address
- Business hours

## 🌐 Deployment

To deploy this website:

1. **Heroku**:
   ```bash
   git push heroku main
   ```

2. **PythonAnywhere**:
   - Upload files
   - Configure web app
   - Set Python version to 3.9+

3. **AWS/Azure**:
   - Create EC2/App Service instance
   - Deploy Flask application
   - Configure domain

## 📈 Performance Tips

- Optimize images before adding
- Use CDN for Font Awesome
- Minimize CSS and JavaScript
- Enable gzip compression
- Use browser caching

## 📝 License

Free to use for educational and commercial purposes.

## 👨‍💻 Author

Created as a professional website template for digital media companies in India.

---

**Note**: Replace contact information, testimonials, and service details with actual company information before launching.
