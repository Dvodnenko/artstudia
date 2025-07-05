import { useContext, useEffect } from 'react'

import NovaShipping from '../NovaShipping/NovaShipping'
// import MeestShipping from '../MeestShipping/MeestShipping'
// import UkrShipping from '../UkrShipping/UkrShipping'
import Shipping from '../Shipping/Shipping'
import ClearButton from '../ClearButton/ClearButton'

import { OrderContext } from '../../../context/OrderContext'

import './OrderShipping.css'


function OrderShipping() {

    const {
			setSelectedShipping,
			selectedLocality,
			setSelectedLocality,
			selectedPoint,
			setSelectedPoint,
			localityError,
			setLocalityError,
			pointError,
			setPointError
		} = useContext(OrderContext)

	function clear() {
		setSelectedShipping(null)
		setSelectedLocality(null)
		setSelectedPoint(null)
	}

	useEffect(() => {
		if (selectedLocality) {
			setLocalityError("")
		} else {
			setLocalityError('Населений пункт для доставки не обраний')
		}
	}, [selectedLocality])

	useEffect(() => {
		if (selectedPoint) {
			setPointError('')
		} else {
			setPointError('Адреса доставки не обрана')
		}
	}, [selectedPoint])

	return (
		<div className='order-form-item'>
			<h2 className='order-shipping-title'>Доставка (Нова Пошта)</h2>
			<p className='order-shipping-error'>{localityError}</p>
			<p className='order-shipping-error'>{pointError}</p>
			<div className='order-shipping'>
				<NovaShipping />
				{/* <Shipping
					id='nova'
					label='Nova Post'
					shippingElement=<NovaShipping />
				/> */}
				{/* <Shipping id='ukr' label='Ukr Post' shippingElement=<UkrShipping /> /> */}
				{/* <Shipping
					id='meest'
					label='Meest Ukraine Post'
					shippingElement=<MeestShipping filterFunction={filter} />
				/> */}
			</div>
			<ClearButton clearFunction={clear} label='Очистити дані доставки' />
		</div>
	)
}


export default OrderShipping
