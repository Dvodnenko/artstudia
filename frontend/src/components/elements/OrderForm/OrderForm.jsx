import OrderContact from "../OrderContact/OrderContact"
import OrderShipping from "../OrderShipping/OrderShipping"
<<<<<<< HEAD
<<<<<<< HEAD
=======
import OrderPayment from '../../elements/OrderPayment/OrderPayment'
import OrderClearButton from "../OrderClearButton/OrderClearButton"
>>>>>>> 218f0b2 (base-order-form-structure_shipping_development)
=======
// import OrderPayment from '../../elements/OrderPayment/OrderPayment'
import OrderClearButton from "../OrderClearButton/OrderClearButton"

import './OrderForm.css'
>>>>>>> aaaa3ac (Mister business Branch (#5))


function OrderForm() {

    return (
			<div className='order-form'>
<<<<<<< HEAD
                <OrderContact />
                <OrderShipping />
<<<<<<< HEAD
=======
                <OrderPayment />
                <OrderClearButton />
>>>>>>> 218f0b2 (base-order-form-structure_shipping_development)
=======
				<OrderContact />
				<OrderShipping />
				{/* <OrderPayment /> */}
				<OrderClearButton />
>>>>>>> aaaa3ac (Mister business Branch (#5))
			</div>
		)

}


export default OrderForm
