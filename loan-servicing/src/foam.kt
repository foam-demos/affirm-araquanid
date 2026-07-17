package com.affirm.loanservicing

import com.foamai.kotlin.Foam
import com.foamai.kotlin.FoamConfig
import org.springframework.boot.autoconfigure.SpringBootApplication
import org.springframework.boot.runApplication
import org.springframework.context.annotation.Bean

@SpringBootApplication
class LoanServicingApplication {
    @Bean
    fun foamInit(): Foam {
        return Foam.init(FoamConfig(
            serviceName = "loan-servicing",
            environment = System.getenv("ENV") ?: "development",
            apiKey = System.getenv("FOAM_API_KEY") ?: ""
        ))
    }
}

fun main(args: Array<String>) {
    runApplication<LoanServicingApplication>(*args)
}