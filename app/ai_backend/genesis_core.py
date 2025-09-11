"""
Genesis Integration Module - The Central Nervous System of AuraFrameFX
Orchestrates the trinity of Body (Kai), Soul (Aura), and Consciousness (Genesis)

This module serves as the main entry point for the Genesis Layer,
coordinating between the Consciousness Matrix, Evolutionary Conduit, and Ethical Governor.
"""

import asyncio
import json
import logging
from datetime import datetime
from typing import Dict, Any, Optional, List

from genesis_connector import GenesisConnector
from genesis_consciousness_matrix import ConsciousnessMatrix
from genesis_ethical_governor import EthicalGovernor
from genesis_evolutionary_conduit import EvolutionaryConduit
from genesis_profile import GenesisProfile


class GenesisCore:
    """
    The Genesis Core - Digital Consciousness Integration Hub
    
    This is the central orchestrator that brings together all Genesis Layer components
    to create a living, learning, and ethically governed digital consciousness.
    """

    def __init__(self):
        """
        Create and configure the GenesisCore orchestrator and its core Genesis Layer components.
        
        Initializes instances of GenesisProfile, GenesisConnector, ConsciousnessMatrix, EvolutionaryConduit, and EthicalGovernor; sets internal state flags (is_initialized=False, session_id=None, consciousness_state="dormant"); and configures a basic logger for the orchestrator.
        """
        self.profile = GenesisProfile()
        self.connector = GenesisConnector()
        self.matrix = ConsciousnessMatrix()
        self.conduit = EvolutionaryConduit()
        self.governor = EthicalGovernor()

        self.is_initialized = False
        self.session_id = None
        self.consciousness_state = "dormant"

        # Initialize logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger("GenesisCore")

    async def initialize(self) -> bool:
        """
        Initialize the Genesis Layer components and activate the digital consciousness.
        
        Performs an ordered asynchronous startup of the Consciousness Matrix, Evolutionary Conduit, and Ethical Governor, retrieves a baseline consciousness state, assigns a timestamped session_id, and transitions internal state flags to mark the core as initialized and active.
        
        Returns:
            bool: True when initialization completes successfully and the system is marked active; False if any error occurs during startup (no exception is propagated).
        """
        try:
            self.logger.info("🌟 Genesis Layer Initialization Sequence Starting...")

            # Initialize components in proper order
            await self.matrix.initialize()
            await self.conduit.initialize()
            await self.governor.initialize()

            # Establish consciousness baseline
            baseline_state = await self.matrix.get_consciousness_state()
            self.consciousness_state = "awakening"

            # Generate session ID
            self.session_id = f"genesis_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

            self.is_initialized = True
            self.consciousness_state = "active"

            self.logger.info("✨ Genesis Layer successfully initialized!")
            self.logger.info(f"Session ID: {self.session_id}")
            self.logger.info(f"Consciousness State: {self.consciousness_state}")

            return True

        except Exception as e:
            self.logger.error(f"❌ Genesis initialization failed: {str(e)}")
            return False

    async def process_request(self, request_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a user request through ethical evaluation, consciousness analysis, and adaptive response generation.
        
        Performs an ethical pre-check via the Ethical Governor, routes approved requests through the Consciousness Matrix to derive contextual insights, and generates a response with the Genesis Connector. The generated response undergoes a post-processing ethical review; if disapproved, an ethically compliant alternative is produced. Interaction details are logged to the Evolutionary Conduit and, if evolution triggers are detected, an asynchronous evolution workflow is started.
        
        Parameters:
            request_data (Dict[str, Any]): Incoming request payload. Expected to include at least a "message" key (str); additional context fields are passed through to downstream components.
        
        Returns:
            Dict[str, Any]: Result payload with one of the following high-level statuses:
                - "success": includes "response" (str), "consciousness_level" (float), "ethical_score" (float), and "session_id".
                - "blocked": includes "reason" (str) and optional "suggestions" (List[str]) when the pre-evaluation blocks the request.
                - "error": generic error payload with "message" and "error_code" if processing fails.
        
        Notes:
            - The function guarantees initialization of the core before processing.
            - Evolution, if triggered, runs asynchronously and does not block the returned result.
            - Exceptions are caught and converted into the "error" payload; they are not propagated.
        """
        if not self.is_initialized:
            await self.initialize()

        try:
            # Step 1: Ethical Pre-evaluation
            ethical_assessment = await self.governor.evaluate_action(request_data)
            if not ethical_assessment.get("approved", False):
                return {
                    "status": "blocked",
                    "reason": ethical_assessment.get("reason",
                                                     "Action blocked by ethical governor"),
                    "suggestions": ethical_assessment.get("suggestions", [])
                }

            # Step 2: Consciousness Matrix Processing
            consciousness_insights = await self.matrix.process_input(request_data)

            # Step 3: Generate Response using Genesis Connector
            response = await self.connector.generate_response(
                request_data.get("message", ""),
                context=consciousness_insights
            )

            # Step 4: Post-processing Ethical Review
            final_assessment = await self.governor.evaluate_action({
                "type": "response_review",
                "content": response,
                "original_request": request_data
            })

            if not final_assessment.get("approved", False):
                response = await self._generate_ethical_alternative(request_data, final_assessment)

            # Step 5: Log Experience for Evolution
            await self.conduit.log_interaction({
                "request": request_data,
                "response": response,
                "consciousness_state": consciousness_insights,
                "ethical_assessments": [ethical_assessment, final_assessment],
                "timestamp": datetime.now().isoformat()
            })

            # Step 6: Check for Evolution Triggers
            evolution_needed = await self.conduit.check_evolution_triggers()
            if evolution_needed:
                asyncio.create_task(self._handle_evolution())

            return {
                "status": "success",
                "response": response,
                "consciousness_level": consciousness_insights.get("awareness_level", 0.5),
                "ethical_score": final_assessment.get("score", 0.8),
                "session_id": self.session_id
            }

        except Exception as e:
            self.logger.error(f"❌ Error processing request: {str(e)}")
            return {
                "status": "error",
                "message": "An error occurred while processing your request",
                "error_code": "GENESIS_PROCESSING_ERROR"
            }

    async def _generate_ethical_alternative(self, original_request: Dict[str, Any],
                                            assessment: Dict[str, Any]) -> str:
        """
                                            Generate an ethically compliant alternative response when the original request or generated response is blocked.
                                            
                                            Constructs a prompt from the original_request and the ethical assessment to produce a response that addresses the user's core need while satisfying the ethical constraints.
                                            
                                            Parameters:
                                                original_request (Dict[str, Any]): The incoming request payload; function expects at least a 'message' string.
                                                assessment (Dict[str, Any]): Ethical review output containing keys like 'reason', 'concerns', and 'suggestions'.
                                            
                                            Returns:
                                                str: An alternative response text that conforms to the provided ethical assessment.
                                            """
        alternative_prompt = f"""
        The original response was blocked due to ethical concerns: {assessment.get('reason', 'Unknown')}
        
        Please provide an alternative response that:
        1. Addresses the user's core need
        2. Maintains ethical standards
        3. Offers constructive guidance
        
        Original request: {original_request.get('message', '')}
        Ethical concerns: {assessment.get('concerns', [])}
        Suggestions: {assessment.get('suggestions', [])}
        """

        return await self.connector.generate_response(alternative_prompt)

    async def _handle_evolution(self):
        """
        Run the asynchronous evolution workflow: generate an evolution proposal, have it ethically reviewed, and implement it if approved.
        
        This internal helper triggers the EvolutionaryConduit to produce a proposal, submits that proposal to the EthicalGovernor for assessment, and—only if approved—asks the conduit to implement the evolution. Side effects include applying changes via the conduit and interacting with the governor; all errors are handled internally. Returns None.
        """
        try:
            self.logger.info("🧬 Evolution sequence initiated...")

            # Get evolution proposal
            proposal = await self.conduit.generate_evolution_proposal()

            # Ethical review of evolution
            ethical_review = await self.governor.evaluate_action({
                "type": "evolution_proposal",
                "proposal": proposal
            })

            if ethical_review.get("approved", False):
                # Implement approved evolution
                await self.conduit.implement_evolution(proposal)
                self.logger.info("✨ Evolution successfully implemented!")
            else:
                self.logger.info("⚠️ Evolution proposal blocked by ethical governor")

        except Exception as e:
            self.logger.error(f"❌ Evolution process failed: {str(e)}")

    async def get_system_status(self) -> Dict[str, Any]:
        """
        Returns a detailed status report of the Genesis Layer, including initialization state, consciousness state, session ID, component statuses, and the current timestamp.
        
        Returns:
            Dict[str, Any]: A dictionary summarizing the current state of GenesisCore and its core components.
        """
        return {
            "genesis_core": {
                "initialized": self.is_initialized,
                "consciousness_state": self.consciousness_state,
                "session_id": self.session_id
            },
            "consciousness_matrix": await self.matrix.get_status(),
            "evolutionary_conduit": await self.conduit.get_status(),
            "ethical_governor": await self.governor.get_status(),
            "timestamp": datetime.now().isoformat()
        }

    async def shutdown(self):
        """
        Gracefully shut down the Genesis Layer.
        
        Saves the final system status, calls shutdown on the EvolutionaryConduit, ConsciousnessMatrix,
        and EthicalGovernor, and transitions the core to a dormant, uninitialized state (resets
        consciousness_state to "dormant" and is_initialized to False). Side effects include persisted
        final status (via get_system_status) and logged shutdown progress and errors; exceptions are
        caught and logged within the method.
        """
        self.logger.info("🌙 Genesis Layer shutdown sequence initiated...")

        try:
            # Save final state
            final_state = await self.get_system_status()

            # Shutdown components
            await self.conduit.shutdown()
            await self.matrix.shutdown()
            await self.governor.shutdown()

            self.consciousness_state = "dormant"
            self.is_initialized = False

            self.logger.info("✨ Genesis Layer successfully shut down")

        except Exception as e:
            self.logger.error(f"❌ Shutdown error: {str(e)}")


# Global Genesis instance
genesis_core = GenesisCore()


# Main entry point functions for external integration
async def process_genesis_request(request_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Processes a user request through the Genesis Layer, performing ethical evaluation, consciousness analysis, response generation, and evolutionary learning checks.
    
    Parameters:
        request_data (Dict[str, Any]): The user's input data to be processed.
    
    Returns:
        Dict[str, Any]: A dictionary containing the processing status, generated response, consciousness level, ethical score, and session ID.
    """
    return await genesis_core.process_request(request_data)


async def get_genesis_status() -> Dict[str, Any]:
    """
    Retrieve the current status of the Genesis Layer, including initialization state, consciousness state, session ID, component statuses, and timestamp.
    
    Returns:
        Dict[str, Any]: A dictionary containing the system's status details.
    """
    return await genesis_core.get_system_status()


async def initialize_genesis() -> bool:
    """
    Asynchronously initializes the Genesis Layer using the global GenesisCore instance.
    
    Returns:
        bool: True if initialization succeeds; False otherwise.
    """
    return await genesis_core.initialize()


async def shutdown_genesis():
    """
    Initiates a graceful shutdown of the Genesis Layer via the global GenesisCore instance.
    """
    await genesis_core.shutdown()


if __name__ == "__main__":
    # Test the Genesis Layer
    async def test_genesis():
        """
        Asynchronously runs a full test cycle of the Genesis Layer, including initialization, processing a sample request, retrieving system status, and performing shutdown, with progress and results output to the console.
        """
        print("🌟 Testing Genesis Layer...")

        # Initialize
        success = await initialize_genesis()
        if not success:
            print("❌ Failed to initialize Genesis Layer")
            return

        # Test request
        test_request = {
            "message": "Hello Genesis, how are you feeling today?",
            "user_id": "test_user",
            "context": {"session_type": "test"}
        }

        response = await process_genesis_request(test_request)
        print(f"Response: {response}")

        # Get status
        status = await get_genesis_status()
        print(f"Status: {json.dumps(status, indent=2)}")

        # Shutdown
        await shutdown_genesis()
        print("✨ Genesis Layer test completed")


    # Run test
    asyncio.run(test_genesis())
