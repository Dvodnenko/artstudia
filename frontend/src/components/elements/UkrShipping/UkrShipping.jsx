import { useContext, useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'

import SearchSystem from '../SearchSystem/SearchSystem'

import { OrderContext } from '../../../context/OrderContext'

import api from '../../../api'

import './UkrShipping.css'

function UkrShipping() {
	const navigate = useNavigate()

	const [ localities, setLocalities ] = useState([])
	const [ points, setPoints ] = useState([])

	const {
		selectedLocality,
		setSelectedLocality,
		setSelectedPoint,
		selectedPoint,
	} = useContext(OrderContext)

	function filterLocality(data, value, addValue = null) {
		const cleanData = data.filter(element =>
			element.title.toLowerCase().startsWith(value.toLowerCase())
		)
		return cleanData
	}

	function filterPoint(data, value, cityRef) {
		const cleanData = data.filter(
			element =>
				element.cityRef === cityRef &&
				element.title.toLowerCase().includes(value.toLowerCase())
		)
		return cleanData
	}

	useEffect(() => {
		// const fetchData = async () => {
		// 	try {
		// 		let responseLocalities = await api.get('/nova/localities/')
		// 		let responsePoints = await api.get('/nova/points/')
		// 		setLocalities(responseLocalities.data.data)
		// 		setPoints(responsePoints.data.data)
		// 	} catch (error) {
		// 		navigate('/')
		// 	}
		// }

		// fetchData()
	}, [])

	return (
		<>
			<SearchSystem
				searchItemName={`locality`}
				searchItemId={`ukr-locality`}
				data={localities}
				value={selectedLocality}
				setValue={setSelectedLocality}
				valueName={`fullTitle`}
				filterFunction={filterLocality}
			/>
			{selectedLocality ? (
				<SearchSystem
					searchItemName={`delivery point`}
					searchItemId={`ukr-point`}
					data={points}
					value={selectedPoint}
					setValue={setSelectedPoint}
					valueName={`title`}
					filterFunction={filterPoint}
					addValue={selectedLocality ? selectedLocality.cityRef : null}
				/>
			) : null}
		</>
	)
}

export default UkrShipping
