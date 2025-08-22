import { useNavigate } from "react-router-dom"


function CartItemOrderButton({ cartItem }) {
    const navigate = useNavigate()
	
    const handleOrder = () => {
		console.log(cartItem)
        navigate(
					`/cart/order/${cartItem.product.id}?category=${cartItem.product.type}s`,
					{
						state: {
							stateOrderData: {
								description: cartItem.product.description,
								items: [{
									title: cartItem.product.title,
									itemPrice: cartItem.product.price * cartItem.quantity,
									quantity: cartItem.quantity,
									weight: cartItem.product.weight * cartItem.quantity,
								}],
							},
						},
					}
				)
    }

	return (
		<>
			<button className='card-order-button' onClick={() => handleOrder()}>
                Order
            </button>
		</>
	)
}

export default CartItemOrderButton
