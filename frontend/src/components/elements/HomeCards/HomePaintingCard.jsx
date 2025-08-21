import { useEffect, useState } from 'react';

import api from '../../../api'
import settings from '../../../config';

import { addToCart, loadCartId } from '../../../utils/cart';


function HomePaintingCard({ item, onClick }) {
    const [imageUrl, setImageUrl] = useState("");

    const img_url = `${settings.apiUrl}/paintings/get_one?title=` + item.title_wos

    useEffect(() => {
        api.get(img_url, {
            responseType: 'blob'
        })
        .then(response => {
            const url = URL.createObjectURL(response.data);
            setImageUrl(url);
            // console.log(imageUrl);
        })
        .catch(error => console.error('Error fetching image:', error));
    }, []);
    
    return (
        <div className='product-container' key={item.title + '_pc'} >
            <div onClick={() => onClick(item, 'painting', false, imageUrl)} 
            className='image' style={{
                    width: '100%',
                    height: '200px',
                    backgroundImage: `url(${imageUrl})`,
                    backgroundSize: 'cover',
                    backgroundPosition: 'center',
                    backgroundRepeat: 'no-repeat'
                }
            }></div>
            
            <div className='info' key={item.title + '_info'}>
                <h3 key={item.title + '_t'}>{item.title}</h3>
                <h3 key={item.title + '_p'}>Price: {item.price} {item.currency}</h3>
                <p key={item.title + '_d'}>
                    {item.short_description}
                    <br key={item.title + '_d_br'}/>
                    {item.available}
                </p>
            </div>

            <button style={{zIndex: 999}} onClick={() => addToCart(item.id)} >Add to Cart</button>
        </div>
    )
}

export default HomePaintingCard
