import { Link } from "react-router-dom";
import './Header.css';

function Header() {
    // You can add cart item count logic here later
    const cartItemsCount = 0;

    return (
        <header>
            <div className="header-brand">
                <div className="header-logo">A</div>
                <h2>
                    <Link to="/">ArtStudia</Link>
                </h2>
            </div>
            
            <nav className="header-nav">
                <Link to="/">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
                        <path d="M10 20v-6h4v6h5v-8h3L12 3 2 12h3v8z"/>
                    </svg>
                    Home
                </Link>
                
                <Link to="/cart" style={{ position: 'relative' }}>
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
                        <path d="M7 4V2C7 1.45 7.45 1 8 1H16C16.55 1 17 1.45 17 2V4H20C20.55 4 21 4.45 21 5S20.55 6 20 6H19V19C19 20.1 18.1 21 17 21H7C5.9 21 5 20.1 5 19V6H4C3.45 6 3 5.55 3 5S3.45 4 4 4H7ZM9 3V4H15V3H9ZM7 6V19H17V6H7Z"/>
                    </svg>
                    Cart
                    {cartItemsCount > 0 && (
                        <span className="cart-badge">{cartItemsCount}</span>
                    )}
                </Link>
            </nav>
        </header>
    );
}

export default Header;
