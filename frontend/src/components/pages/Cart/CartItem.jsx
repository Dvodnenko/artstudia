import { useEffect } from "react"

import CartItemOrderButton from "../../elements/CartItemOrderButton/CartItemOrderButton"


function CartItem({ cartItem }) {

    return (
        <div className='product-container' key={cartItem.title + '_pc'}>

            <div className="info" key={cartItem.title + '_info'}>
                <h3 key={cartItem.title + '_t'}>{cartItem.title}</h3>
                <h3 key={cartItem.title + '_p'}>Price: {cartItem.price}₴</h3>
                <h3 key={cartItem.title + '_q'}>Quantity: {cartItem.quantity}</h3>
                <p key={cartItem.title + '_d'}>
                    {cartItem.description}
                    <br key={cartItem.title + '_d_br'}/>
                    {cartItem.available}
                </p>
            </div>

            <CartItemOrderButton cartItem={cartItem} />
        </div>
    )
}


export default CartItem
