import { createContext, useState, useEffect } from 'react'

import api from '../api'


const BaseContext = createContext()


const BaseContextProvider = ({ children }) => {
    // const [ isNovaCached, setIsNovaCached ] = useState(false)

	const [ ignoreValue, setIgnoreValue ] = useState(null)

	useEffect(() => {
		const cacheLocalitiesNova = async () => {
			try {
				await api.post('/nova/localities/cache')
			} catch (error) {}
		}
		const cachePointsNova = async () => {
			try {
				await api.post('/nova/points/cache')
			} catch (error) {}
		}
		cacheLocalitiesNova()
		cachePointsNova()
	}, [])

	return (
		<BaseContext.Provider
			value={{
				ignoreValue
				// isNovaCached,
				// searchItem,
				// setSearchItem,
				// searchFilteredElements,
				// setSearchFilteredElements
			}}
		>
			{children}
		</BaseContext.Provider>
	)
}


export { BaseContext, BaseContextProvider };
