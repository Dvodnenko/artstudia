import { useState, useEffect } from "react";

import api from "../../../api";
import Cookies from 'js-cookie';

import CartItem from "./CartItem";


function checkCart() {
    let cart = Cookies.get('cart_id')

    return cart
}


function Cart() {
    const [loading, setLoading] = useState(true)
    const [cartInfo, setCartInfo] = useState()
    const [cartId, setCartId] = useState(checkCart())


    useEffect(() => {
        const createCart = async () => {
            await api.post('/carts/create')
                .then((response) => {
                    Cookies.set('cart_id', response.data.id)
                })
            location.reload()
        }

        if (Cookies.get('cart_id') == undefined) {
            createCart()
        }

        const getRes = async () => {
            const data = await api.get(
                `/carts/cart_info?cart_id=${cartId}`)
                
            .then((response) => {
                console.log(response.data)
                setCartInfo(response.data)
            })
            .catch((error) => {
                // createCart()
            })
            setLoading(false);
        };
    
        getRes();
    }, []);
    if (loading) return <div>Loading...</div>;

    console.log(cartInfo)

    return (
        <>
            <h2>My Cart</h2>

            <main className="products-container">
                {cartInfo.status}
                {cartInfo.cart_items.length == 0 ? <h2>Your Cart Is Empty</h2> : <></>}

                {cartInfo.cart_items.map((cartItem, _) => (
                    <>
                        <CartItem cartItem={cartItem} />
                    </>
                ))}
            </main>
        </>
    )
}


export default Cart
