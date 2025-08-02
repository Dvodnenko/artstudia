import { useContext, useEffect } from 'react'
<<<<<<< HEAD
import { OrderContext } from '../../../context/OrderContext'
=======

import NovaShipping from '../NovaShipping/NovaShipping'
// import MeestShipping from '../MeestShipping/MeestShipping'
// import UkrShipping from '../UkrShipping/UkrShipping'
import Shipping from '../Shipping/Shipping'
import ClearButton from '../ClearButton/ClearButton'

import { OrderContext } from '../../../context/OrderContext'

import './OrderShipping.css'
>>>>>>> aaaa3ac (Mister business Branch (#5))


function OrderShipping() {

<<<<<<< HEAD
    const { selectedShipping, setSelectedShipping } = useContext(OrderContext)

    function changeShipping(event) {
        setSelectedShipping(event.target.value)
    }
=======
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
>>>>>>> aaaa3ac (Mister business Branch (#5))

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
<<<<<<< HEAD
			<div className='order-radio'>
				<label for='nova'>Nova poshta</label>
				<input
					type='radio'
					id='nova'
					name='nova'
					value='nova'
					checked={selectedShipping === 'nova'}
					onChange={changeShipping}
				/>
			</div>
			<div className='order-radio'>
				<label for='ukr'>UKR poshta</label>
				<input
					type='radio'
					id='ukr'
					name='ukr'
					value='ukr'
					checked={selectedShipping === 'ukr'}
					onChange={changeShipping}
				/>
			</div>
			<div className='order-radio'>
				<label for='meest'>Meest poshta</label>
				<input
					type='radio'
					id='meest'
					name='meest'
					value='meest'
					checked={selectedShipping === 'meest'}
					onChange={changeShipping}
				/>
=======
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
>>>>>>> aaaa3ac (Mister business Branch (#5))
			</div>
			<ClearButton clearFunction={clear} label='Очистити дані доставки' />
		</div>
	)
}


export default OrderShipping
