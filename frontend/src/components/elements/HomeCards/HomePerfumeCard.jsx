import { useEffect, useState } from 'react';
import api from '../../../api';
import settings from '../../../config';

import { createCart, loadCartId } from '../../../utils/cart';

function HomePerfumeCard({ item, onClick }) {
    const [imageUrl, setImageUrl] = useState("");

    const img_url = `${settings.apiUrl}/perfumes/get_one?id=` + item.id;

    useEffect(() => {
        api.get(img_url, {
            responseType: 'blob'
        })
        .then(response => {
            const url = URL.createObjectURL(response.data);
            setImageUrl(url);
        })
        .catch(error => console.error('Error fetching image:', error));
    }, []);

    return (
        <div className='product-container' key={item.title + '_pc'}>
            <div 
                onClick={() => onClick(item, 'perfume', false, imageUrl)}
                className="image" 
                style={{
                    backgroundImage: imageUrl ? `url(${imageUrl})` : 'none'
                }}
                role="button"
                tabIndex={0}
                onKeyDown={(e) => {
                    if (e.key === 'Enter' || e.key === ' ') {
                        onClick(item, 'perfume', false, imageUrl);
                    }
                }}
            >
                {!imageUrl && (
                    <div style={{ 
                        display: 'flex', 
                        alignItems: 'center', 
                        justifyContent: 'center',
                        height: '100%',
                        color: 'var(--text-muted)',
                        fontSize: '2rem'
                    }}>
                        🌸
                    </div>
                )}
            </div>
            
            <div className='product-info'>
                <h3 className='product-title'>{item.title}</h3>
                <p className='product-description'>
                    {item.description}
                </p>
                <div className='product-footer'>
                    <div className='product-price'>{item.price} {item.currency}</div>
                    <div className='availability-status'>
                        {item.available >= 1 ? (
                            <span className='availability-badge available'>
                                ✅ Available
                            </span>
                        ) : (
                            <span className='availability-badge unavailable'>
                                ❌ Not Available
                            </span>
                        )}
                    </div>
                </div>
            </div>
            
            {item.available >= 1 ? (
                <button 
                    className='add-to-cart-btn' 
                    onClick={(e) => {
                        if (!loadCartId()) createCart()
                        e.stopPropagation();
                        import('../../../utils/cart').then(({ addToCart }) => addToCart(item.id));
                    }}
                    style={{ marginTop: 'auto' }}
                >
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
                        <path d="M7 4V2C7 1.45 7.45 1 8 1H16C16.55 1 17 1.45 17 2V4H20C20.55 4 21 4.45 21 5S20.55 6 20 6H19V19C19 20.1 18.1 21 17 21H7C5.9 21 5 20.1 5 19V6H4C3.45 6 3 5.55 3 5S3.45 4 4 4H7ZM9 3V4H15V3H9ZM7 6V19H17V6H7Z"/>
                    </svg>
                    Add to Cart
                </button>
            ) : (
                <button 
                    className='add-to-cart-btn unavailable-btn' 
                    disabled
                    style={{ marginTop: 'auto' }}
                >
                    Out of Stock
                </button>
            )}
        </div>
    );
}

export default HomePerfumeCard;
