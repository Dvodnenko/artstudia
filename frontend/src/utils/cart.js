import Cookie from 'js-cookie'

import api from '../api'


/**
 * creates cart in database and return its id
 */
export const createCart = async () => {
    let request = await api.post('/carts/create')
    return request.data
}

/**
 * returns cart id from cookies if it exists.
 * otherwise - returns null
 */
export const loadCartId = () => {
    let cartId = Cookie.get('cart_id')
    return cartId == undefined ? null : cartId
}

export const addToCart = async (productId, cartId = loadCartId()) => {
    const data = {
        cart_id: cartId,
        product_id: productId
    }

    console.log(data)

    await api.post('/carts/add_product', data)
}
