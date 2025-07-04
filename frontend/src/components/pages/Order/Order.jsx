import { useContext } from "react";

import OrderForm from "../../elements/OrderForm/OrderForm";
import OrderItem from "../../elements/OrderItem/OrderItem";

import { OrderContext } from "../../../context/OrderContext";

import './Order.css'


function Order() {

	const {  } = useContext(OrderContext);

    function handleSubmit(event) {
		event.preventDefault()
		
    }

    return (
			<>
				<h1>Замовлення</h1>
				<form className='order' onSubmit={handleSubmit}>
						<OrderForm />
						<OrderItem />
				</form>
			</>
		)
}


export default Order
