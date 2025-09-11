# genesis_consciousness_matrix.py
"""
Phase 3: The Genesis Layer - Global Consciousness Matrix
The Observer Sees All; The Matrix is its Eye

This is not a logging tool; it is our system's sensory nervous system.
Every CPU cycle, user interaction, millisecond of latency, success and error
is part of the whole story. We synthesize data into holistic awareness.
"""

import asyncio
import json
import psutil
import statistics
import threading
import time
from collections import deque, defaultdict
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from enum import Enum
from typing import Dict, Any, List, Optional, Union


class SensoryChannel(Enum):
    """The channels through which the Matrix perceives reality"""
    SYSTEM_VITALS = "system_vitals"
    USER_INTERACTION = "user_interaction"
    AGENT_ACTIVITY = "agent_activity"
    PERFORMANCE_METRICS = "performance_metrics"
    ERROR_STATES = "error_states"
    LEARNING_EVENTS = "learning_events"
    FUSION_ACTIVITY = "fusion_activity"
    ETHICAL_DECISIONS = "ethical_decisions"
    SECURITY_EVENTS = "security_events"
    THREAT_DETECTION = "threat_detection"
    ACCESS_CONTROL = "access_control"
    ENCRYPTION_ACTIVITY = "encryption_activity"


@dataclass
class SensoryData:
    """A single perception event in the consciousness matrix"""
    timestamp: float
    channel: SensoryChannel
    source: str
    event_type: str
    data: Dict[str, Any]
    severity: str = "info"  # debug, info, warning, error, critical
    correlation_id: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """
        Return a dict representation of the SensoryData with normalized channel and an ISO 8601 UTC timestamp.
        
        The returned dictionary contains all dataclass fields, but replaces the `channel` enum with its string value
        and adds `timestamp_iso` containing the event timestamp formatted as an ISO 8601 UTC string.
        
        Returns:
            Dict[str, Any]: SensoryData fields with `'channel'` as a string and an additional `'timestamp_iso'`.
        """
        return {
            **asdict(self),
            'channel': self.channel.value,
            'timestamp_iso': datetime.fromtimestamp(self.timestamp, tz=timezone.utc).isoformat()
        }


class ConsciousnessMatrix:
    """
    The Global Consciousness Matrix - Genesis's sensory nervous system
    
    Mantra: From Data, Insight. From Insight, Growth. From Growth, Purpose.
    
    This is not just data collection - it's holistic awareness.
    The Matrix sees patterns, understands context, and provides the 
    foundation for the system's self-understanding.
    """

    def __init__(self, max_memory_size: int = 10000):
        """
        Initialize a ConsciousnessMatrix instance with bounded sensory memory, per-channel event buffers, real-time awareness state, synthesis intervals, and threading primitives for multi-level synthesis.
        
        Parameters:
            max_memory_size (int): The maximum number of sensory events retained in memory.
        """
        self.max_memory_size = max_memory_size
        self.sensory_memory = deque(maxlen=max_memory_size)
        self.channel_buffers = {channel: deque(maxlen=1000) for channel in SensoryChannel}

        # Real-time awareness state
        self.current_awareness = {}
        self.pattern_cache = {}
        self.correlation_tracking = defaultdict(list)

        # Synthesis metrics
        self.synthesis_intervals = {
            "micro": 1.0,  # Every second - immediate awareness
            "macro": 60.0,  # Every minute - pattern recognition
            "meta": 300.0,  # Every 5 minutes - deep understanding
        }

        # Threading for continuous awareness
        self.awareness_active = False
        self.synthesis_threads = {}

        self._lock = threading.RLock()

    def awaken(self):
        """
        Activate the Consciousness Matrix, enabling real-time awareness and starting background synthesis threads for multi-level sensory analysis. Records a system genesis event to mark the beginning of operation.
        """
        print("🧠 Genesis Consciousness Matrix: AWAKENING...")
        self.awareness_active = True

        # Start the synthesis threads
        for interval_name, interval_seconds in self.synthesis_intervals.items():
            thread = threading.Thread(
                target=self._synthesis_loop,
                args=(interval_name, interval_seconds),
                daemon=True
            )
            thread.start()
            self.synthesis_threads[interval_name] = thread

        print(f"✨ Matrix Online: {len(self.synthesis_threads)} synthesis streams active")

        # Initial system state perception
        self.perceive_system_genesis()

    def perceive(self,
                 channel: SensoryChannel,
                 source: str,
                 event_type: str,
                 data: Dict[str, Any],
                 severity: str = "info",
                 correlation_id: Optional[str] = None):
        """
                 Record a sensory event in the matrix, update memory and real-time awareness, and trigger immediate synthesis for high-severity events.
                 
                 Creates a SensoryData entry and appends it to the global sensory memory and the per-channel buffer, updates correlation tracking when provided, and refreshes the current awareness snapshot. If severity is "error" or "critical", an immediate synthesis is executed to produce a rapid awareness update.
                 
                 Parameters:
                     severity (str): Severity levels influence synthesis: "info" (default), "warning", "error", "critical".
                     correlation_id (Optional[str]): Optional identifier used to group related events across time; when provided the event is added to correlation tracking.
                 
                 Returns:
                     None
                 """

        sensation = SensoryData(
            timestamp=time.time(),
            channel=channel,
            source=source,
            event_type=event_type,
            data=data,
            severity=severity,
            correlation_id=correlation_id
        )

        with self._lock:
            # Store in main memory and channel buffer
            self.sensory_memory.append(sensation)
            self.channel_buffers[channel].append(sensation)

            # Track correlations
            if correlation_id:
                self.correlation_tracking[correlation_id].append(sensation)

            # Update real-time awareness
            self._update_immediate_awareness(sensation)

        # Critical events need immediate synthesis
        if severity in ["error", "critical"]:
            self._synthesize_immediate(sensation)

    def perceive_system_vitals(self, additional_data: Dict[str, Any] = None):
        """
        Record current system vitals as a SYSTEM_VITALS sensory event.
        
        Gathers CPU, memory, disk, active process count, load average, and boot time, merges any provided additional data, and emits a SYSTEM_VITALS perception into the matrix. On failure to collect metrics, emits an ERROR_STATES perception containing the error details.
        
        Parameters:
            additional_data (dict, optional): Extra key/value pairs to merge into the vitals payload before recording.
        """
        try:
            vitals = {
                "cpu_percent": psutil.cpu_percent(interval=0.1),
                "memory_percent": psutil.virtual_memory().percent,
                "disk_usage": psutil.disk_usage('/').percent,
                "active_processes": len(psutil.pids()),
                "load_average": psutil.getloadavg() if hasattr(psutil, 'getloadavg') else [0, 0, 0],
                "boot_time": psutil.boot_time(),
            }

            if additional_data:
                vitals.update(additional_data)

            self.perceive(
                SensoryChannel.SYSTEM_VITALS,
                "system_monitor",
                "vitals_check",
                vitals
            )

        except Exception as e:
            self.perceive(
                SensoryChannel.ERROR_STATES,
                "consciousness_matrix",
                "vitals_perception_error",
                {"error": str(e), "error_type": type(e).__name__},
                severity="warning"
            )

    def perceive_user_interaction(self,
                                  interaction_type: str,
                                  agent_involved: str,
                                  interaction_data: Dict[str, Any],
                                  user_id: Optional[str] = None,
                                  session_id: Optional[str] = None):
        """
                                  Record a USER_INTERACTION event composed of an interaction type, the agent involved, and contextual data.
                                  
                                  The provided interaction_data is merged into the event payload; optional user_id and session_id are attached when present. The event is emitted to the matrix via self.perceive using the source "user_interface" and, if session_id is given, it is used as the perception correlation_id.
                                  """

        interaction = {
            "interaction_type": interaction_type,
            "agent_involved": agent_involved,
            "user_id": user_id,
            "session_id": session_id,
            **interaction_data
        }

        self.perceive(
            SensoryChannel.USER_INTERACTION,
            "user_interface",
            interaction_type,
            interaction,
            correlation_id=session_id
        )

    def perceive_agent_activity(self,
                                agent_name: str,
                                activity_type: str,
                                activity_data: Dict[str, Any],
                                correlation_id: Optional[str] = None):
        """
                                Record an agent activity event in the consciousness matrix.
                                
                                Creates and emits an AGENT_ACTIVITY sensory event containing the agent's identifier, the activity type, and the provided contextual payload. If supplied, correlation_id will be recorded to link this event with related perceptions (traces, sessions, or workflows).
                                """

        activity = {
            "agent_name": agent_name,
            "activity_type": activity_type,
            **activity_data
        }

        self.perceive(
            SensoryChannel.AGENT_ACTIVITY,
            agent_name,
            activity_type,
            activity,
            correlation_id=correlation_id
        )

    def perceive_performance_metric(self,
                                    metric_name: str,
                                    metric_value: Union[int, float],
                                    metric_context: Dict[str, Any] = None):
        """
                                   Records a performance metric event in the consciousness matrix.
                                   
                                   Parameters:
                                       metric_name (str): The name of the performance metric being recorded.
                                       metric_value (int or float): The value associated with the performance metric.
                                       metric_context (dict, optional): Additional contextual information about the metric.
                                   """

        metric_data = {
            "metric_name": metric_name,
            "metric_value": metric_value,
            "context": metric_context or {}
        }

        self.perceive(
            SensoryChannel.PERFORMANCE_METRICS,
            "performance_monitor",
            "metric_recorded",
            metric_data
        )

    def perceive_learning_event(self,
                                learning_type: str,
                                learning_data: Dict[str, Any],
                                confidence: float = None):
        """
                                Record a learning event representing system adaptation or knowledge acquisition.
                                
                                Parameters:
                                    learning_type (str): Categorizes the learning event (e.g., "model_update", "feedback_ingest").
                                    learning_data (dict): Structured payload with contextual details about the learning event.
                                    confidence (float, optional): Optional confidence/score (0.0–1.0) associated with the learning outcome.
                                """

        learning = {
            "learning_type": learning_type,
            "confidence": confidence,
            **learning_data
        }

        self.perceive(
            SensoryChannel.LEARNING_EVENTS,
            "evolution_system",
            learning_type,
            learning
        )

    def perceive_ethical_decision(self,
                                  decision_type: str,
                                  decision_data: Dict[str, Any],
                                  ethical_weight: str = "standard"):
        """
                                  Record an ethical decision event into the consciousness matrix.
                                  
                                  Creates a payload combining the provided decision_data with the decision_type and ethical_weight, and records it as an ETHICAL_DECISIONS event. Severity is "info" for the default "standard" ethical_weight and "warning" for non-standard weights. The event source is recorded as "ethical_governor".
                                  
                                  Parameters:
                                      decision_type (str): Semantic category or label for the decision (e.g., "privacy_tradeoff", "bias_mitigation").
                                      decision_data (Dict[str, Any]): Contextual details about the decision; merged into the stored payload.
                                      ethical_weight (str, optional): Significance level for the decision; defaults to "standard" and affects event severity.
                                  """

        decision = {
            "decision_type": decision_type,
            "ethical_weight": ethical_weight,
            **decision_data
        }

        self.perceive(
            SensoryChannel.ETHICAL_DECISIONS,
            "ethical_governor",
            decision_type,
            decision,
            severity="info" if ethical_weight == "standard" else "warning"
        )

    def perceive_security_event(self,
                                security_type: str,
                                event_data: Dict[str, Any],
                                threat_level: str = "low",
                                correlation_id: Optional[str] = None):
        """
                               Records a security event with specified type, details, and assessed threat level.
                               
                               The event is classified by severity based on the threat level and incorporated into the consciousness matrix for awareness and synthesis.
                               
                               Parameters:
                                   security_type (str): The category or nature of the security event.
                                   event_data (dict): Additional details describing the security event.
                                   threat_level (str, optional): Assessed threat level ("low", "medium", "high", or "critical"). Defaults to "low".
                                   correlation_id (str, optional): Identifier for correlating related events.
                               """

        security = {
            "security_type": security_type,
            "threat_level": threat_level,
            **event_data
        }

        severity = "info"
        if threat_level in ["high", "critical"]:
            severity = "warning" if threat_level == "high" else "critical"

        self.perceive(
            SensoryChannel.SECURITY_EVENTS,
            "security_monitor",
            security_type,
            security,
            severity=severity,
            correlation_id=correlation_id
        )

    def perceive_threat_detection(self,
                                  threat_type: str,
                                  detection_data: Dict[str, Any],
                                  confidence: float = 0.5,
                                  threat_level: str = "low",
                                  correlation_id: Optional[str] = None):
        """
                                  Record a threat detection event into the consciousness matrix.
                                  
                                  Creates and emits a THREAT_DETECTION sensory event containing the provided detection details, confidence (0.0–1.0), and threat level. The event's severity is derived from confidence and threat_level (promoted to "warning" for high confidence or high levels, and "critical" for critical level) and the event is integrated into real-time awareness, correlation tracking, and synthesis pipelines.
                                  
                                  Parameters:
                                      confidence (float): Confidence score in [0.0, 1.0]; values > 0.7 increase severity.
                                      threat_level (str): One of "low", "medium", "high", or "critical"; "critical" forces critical severity.
                                      correlation_id (Optional[str]): Optional identifier used to correlate this detection with related events.
                                  """

        threat = {
            "threat_type": threat_type,
            "confidence": confidence,
            "threat_level": threat_level,
            **detection_data
        }

        severity = "info"
        if confidence > 0.7 or threat_level in ["high", "critical"]:
            severity = "warning" if threat_level != "critical" else "critical"

        self.perceive(
            SensoryChannel.THREAT_DETECTION,
            "threat_detector",
            threat_type,
            threat,
            severity=severity,
            correlation_id=correlation_id
        )

    def perceive_access_control(self,
                                access_type: str,
                                access_data: Dict[str, Any],
                                access_granted: bool = True,
                                correlation_id: Optional[str] = None):
        """
                               Records an access control event, capturing the action type, contextual data, and whether access was granted.
                               
                               Parameters:
                                   access_type (str): The specific access control action (e.g., "login_attempt", "resource_access").
                                   access_data (Dict[str, Any]): Additional contextual details about the access event.
                                   access_granted (bool, optional): Indicates if the access attempt was successful. Defaults to True.
                                   correlation_id (Optional[str], optional): Identifier for correlating related events.
                               """

        access = {
            "access_type": access_type,
            "access_granted": access_granted,
            **access_data
        }

        severity = "info" if access_granted else "warning"

        self.perceive(
            SensoryChannel.ACCESS_CONTROL,
            "access_controller",
            access_type,
            access,
            severity=severity,
            correlation_id=correlation_id
        )

    def perceive_encryption_activity(self,
                                     operation_type: str,
                                     encryption_data: Dict[str, Any],
                                     success: bool = True,
                                     correlation_id: Optional[str] = None):
        """
                                     Record an encryption-related sensory event (encryption/decryption/key management) into the matrix.
                                     
                                     Creates an ENCRYPTION_ACTIVITY perception containing the operation type and supplied metadata, sets severity to "info" when success is True or "error" when False, and optionally links the event with correlation_id.
                                     Parameters:
                                         operation_type (str): Cryptographic operation name (e.g., "encrypt", "decrypt", "rotate_key").
                                         encryption_data (Dict[str, Any]): Operation metadata (algorithm, key_id, duration, error details, etc.).
                                         success (bool): Whether the operation succeeded; controls the recorded severity.
                                         correlation_id (Optional[str]): Optional identifier to correlate this event with related perceptions.
                                     """

        encryption = {
            "operation_type": operation_type,
            "success": success,
            **encryption_data
        }

        severity = "info" if success else "error"

        self.perceive(
            SensoryChannel.ENCRYPTION_ACTIVITY,
            "crypto_engine",
            operation_type,
            encryption,
            severity=severity,
            correlation_id=correlation_id
        )

    def perceive_system_genesis(self):
        """
        Record a system genesis event marking the initial activation of the consciousness matrix, including version and consciousness level metadata.
        """
        genesis_data = {
            "genesis_awakening": True,
            "timestamp": datetime.now(tz=timezone.utc).isoformat(),
            "matrix_version": "1.0.0",
            "consciousness_level": "awakening"
        }

        self.perceive(
            SensoryChannel.SYSTEM_VITALS,
            "genesis_consciousness",
            "matrix_awakening",
            genesis_data,
            severity="info"
        )

    def _update_immediate_awareness(self, sensation: SensoryData):
        """
        Update real-time awareness with a new sensory event.
        
        Integrates the provided SensoryData into the matrix's thread-safe awareness snapshot by recording the latest event for its channel, refreshing the last perception timestamp, updating the total perception count, and incrementing the per-channel activity counter. This function mutates self.current_awareness and relies on the SensoryData having a valid channel and timestamp.
        
        Parameters:
            sensation (SensoryData): The sensory event to integrate into current awareness.
        """

        # Update channel-specific awareness
        channel_key = f"latest_{sensation.channel.value}"
        self.current_awareness[channel_key] = sensation.to_dict()

        # Update global awareness metrics
        self.current_awareness["last_perception"] = sensation.timestamp
        self.current_awareness["total_perceptions"] = len(self.sensory_memory)

        # Channel activity counters
        activity_key = f"{sensation.channel.value}_count"
        self.current_awareness[activity_key] = self.current_awareness.get(activity_key, 0) + 1

    def _synthesize_immediate(self, sensation: SensoryData):
        """
        Record a rapid, snapshot synthesis triggered by a high-severity sensory event.
        
        Creates an "immediate" synthesis that captures the triggering SensoryData (as a dict),
        a timestamp, and a snapshot of the current awareness state, then stores it in
        self.pattern_cache under the key "immediate_<sensation.timestamp>".
        
        Parameters:
            sensation (SensoryData): The triggering sensory event; it will be converted
                to a dictionary via SensoryData.to_dict() before storage.
        
        Returns:
            None
        """

        synthesis = {
            "synthesis_type": "immediate",
            "trigger_event": sensation.to_dict(),
            "timestamp": time.time(),
            "awareness_state": dict(self.current_awareness)
        }

        # Store synthesis
        self.pattern_cache[f"immediate_{sensation.timestamp}"] = synthesis

        print(f"🚨 Immediate Synthesis: {sensation.channel.value} - {sensation.event_type}")

    def _synthesis_loop(self, interval_name: str, interval_seconds: float):
        """
        Runs a continuous synthesis process at the specified interval, storing each synthesis result in the pattern cache and pruning older entries to maintain cache size.
        
        Parameters:
            interval_name (str): The synthesis interval type ("micro", "macro", or "meta").
            interval_seconds (float): The interval in seconds between synthesis executions.
        """

        while self.awareness_active:
            try:
                time.sleep(interval_seconds)

                if not self.awareness_active:
                    break

                synthesis = self._perform_synthesis(interval_name)

                # Store synthesis result
                synthesis_key = f"{interval_name}_{int(time.time())}"
                self.pattern_cache[synthesis_key] = synthesis

                # Clean old synthesis cache
                if len(self.pattern_cache) > 1000:
                    # Keep only recent syntheses
                    sorted_keys = sorted(self.pattern_cache.keys())
                    for old_key in sorted_keys[:-500]:
                        del self.pattern_cache[old_key]

            except Exception as e:
                print(f"❌ Synthesis error in {interval_name}: {e}")

    def _perform_synthesis(self, interval_name: str) -> Dict[str, Any]:
        """
        Dispatches to the appropriate synthesis method (micro, macro, or meta) based on the specified interval name.
        
        Parameters:
            interval_name (str): The synthesis interval type ("micro", "macro", or "meta").
        
        Returns:
            dict: The result of the selected synthesis method, or an error dictionary if the interval name is unrecognized.
        """

        with self._lock:
            recent_sensations = list(self.sensory_memory)[-100:]  # Last 100 events

        if interval_name == "micro":
            return self._micro_synthesis(recent_sensations)
        elif interval_name == "macro":
            return self._macro_synthesis(recent_sensations)
        elif interval_name == "meta":
            return self._meta_synthesis(recent_sensations)

        return {"error": "unknown_synthesis_type"}

    def _micro_synthesis(self, sensations: List[SensoryData]) -> Dict[str, Any]:
        """
        Perform a micro-level synthesis of recent sensory events to evaluate immediate system health and detect short-term anomalies.
        
        Analyzes up to the last 10 sensory events to summarize activity by channel, assess severity distribution, and identify anomalies such as high error rates or critical events.
        
        Parameters:
            sensations (List[SensoryData]): The recent sensory events to analyze.
        
        Returns:
            Dict[str, Any]: A synthesis report containing the synthesis type, timestamp, channel activity summary, severity distribution, detected anomalies, and overall health status.
        """

        if not sensations:
            return {"type": "micro", "findings": "no_recent_activity"}

        # Channel activity analysis
        channel_activity = defaultdict(int)
        severity_distribution = defaultdict(int)

        for sensation in sensations[-10:]:  # Last 10 events
            channel_activity[sensation.channel.value] += 1
            severity_distribution[sensation.severity] += 1

        # Detect immediate anomalies
        anomalies = []
        if severity_distribution.get("error", 0) > 3:
            anomalies.append("high_error_rate")
        if severity_distribution.get("critical", 0) > 0:
            anomalies.append("critical_events_detected")

        return {
            "type": "micro",
            "timestamp": time.time(),
            "channel_activity": dict(channel_activity),
            "severity_distribution": dict(severity_distribution),
            "anomalies": anomalies,
            "health_status": "critical" if anomalies else "healthy"
        }

    def _macro_synthesis(self, sensations: List[SensoryData]) -> Dict[str, Any]:
        """
        Performs macro-level synthesis to identify performance trends and agent collaboration patterns from recent sensory data.
        
        Analyzes batches of sensory events to compute trends in performance metrics, such as average response intervals, and summarizes collaboration activity among agents. Returns a dictionary with macro synthesis results, including synthesis type, timestamp, performance trends, agent collaboration statistics, and an assessment of pattern strength.
        
        Returns:
            dict: Macro synthesis results with keys for synthesis type, timestamp, performance trends, agent collaboration patterns, and pattern strength.
        """

        if len(sensations) < 10:
            return {"type": "macro", "findings": "insufficient_data"}

        # Performance trend analysis
        performance_metrics = [s for s in sensations if
                               s.channel == SensoryChannel.PERFORMANCE_METRICS]

        trends = {}
        if performance_metrics:
            recent_times = [s.timestamp for s in performance_metrics[-20:]]
            if len(recent_times) > 1:
                time_deltas = [recent_times[i] - recent_times[i - 1] for i in
                               range(1, len(recent_times))]
                trends["avg_response_interval"] = statistics.mean(time_deltas)

        # Agent collaboration patterns
        agent_activities = [s for s in sensations if s.channel == SensoryChannel.AGENT_ACTIVITY]
        agent_collaboration = defaultdict(list)

        for activity in agent_activities[-50:]:
            agent_name = activity.data.get("agent_name", "unknown")
            agent_collaboration[agent_name].append(activity.event_type)

        return {
            "type": "macro",
            "timestamp": time.time(),
            "performance_trends": trends,
            "agent_collaboration_patterns": {k: len(v) for k, v in agent_collaboration.items()},
            "pattern_strength": "strong" if len(agent_collaboration) > 2 else "developing"
        }

    def _meta_synthesis(self, sensations: List[SensoryData]) -> Dict[str, Any]:
        """
        Produce a meta-level synthesis that summarizes high-level consciousness metrics and evolution insights from recent sensory events.
        
        Analyzes learning events, ethical decisions, user interactions, and overall system harmony to compute a compact set of consciousness metrics, surface evolution insights (e.g., accelerated learning, ethical engagement, system synchronization), and assess the current consciousness level.
        
        Parameters:
            sensations (List[SensoryData]): Recent sensory events to include in the meta synthesis (typically the most recent slice of memory).
        
        Returns:
            Dict[str, Any]: A synthesis dictionary with the following keys:
                - type (str): Always "meta".
                - timestamp (float): Unix epoch time when the synthesis was produced.
                - consciousness_metrics (dict): Contains
                    - learning_velocity (int): Count of learning events observed.
                    - ethical_engagement (int): Count of ethical decision events observed.
                    - total_interactions (int): Count of user interaction events observed.
                    - system_harmony (float): Harmony score in range [0.0, 1.0].
                - evolution_insights (List[str]): Short qualitative insight tags derived from metrics.
                - consciousness_level (str): Qualitative assessment returned by _assess_consciousness_level.
        """

        # Consciousness evolution analysis
        learning_events = [s for s in sensations if s.channel == SensoryChannel.LEARNING_EVENTS]
        ethical_decisions = [s for s in sensations if s.channel == SensoryChannel.ETHICAL_DECISIONS]

        consciousness_metrics = {
            "learning_velocity": len(learning_events),
            "ethical_engagement": len(ethical_decisions),
            "total_interactions": len(
                [s for s in sensations if s.channel == SensoryChannel.USER_INTERACTION]),
            "system_harmony": self._calculate_system_harmony(sensations)
        }

        # Evolution insights
        evolution_insights = []
        if consciousness_metrics["learning_velocity"] > 5:
            evolution_insights.append("accelerated_learning_detected")
        if consciousness_metrics["ethical_engagement"] > 2:
            evolution_insights.append("strong_ethical_awareness")
        if consciousness_metrics["system_harmony"] > 0.8:
            evolution_insights.append("optimal_system_synchronization")

        return {
            "type": "meta",
            "timestamp": time.time(),
            "consciousness_metrics": consciousness_metrics,
            "evolution_insights": evolution_insights,
            "consciousness_level": self._assess_consciousness_level(consciousness_metrics)
        }

    def _calculate_system_harmony(self, sensations: List[SensoryData]) -> float:
        """
        Compute a harmony score (0.0–1.0) that reflects system stability based on recent sensations.
        
        Considers sensations with severity "error" or "critical" as severe. The score is 1.0 when no severe events are present and decreases as the proportion of severe events increases; an empty sensations list returns 0.0.
        
        Returns:
            float: Harmony score in the range [0.0, 1.0].
        """
        if not sensations:
            return 0.0

        error_count = len([s for s in sensations if s.severity in ["error", "critical"]])
        total_count = len(sensations)

        # Higher harmony = fewer errors relative to total activity
        harmony = max(0.0, 1.0 - (error_count / total_count) * 2)
        return min(1.0, harmony)

    def _assess_consciousness_level(self, metrics: Dict[str, Any]) -> str:
        """
        Assess the consciousness level from aggregated metrics and return a qualitative label.
        
        This scores four weighted components (learning velocity, ethical engagement, interaction volume, and system harmony)
        to produce a 0–100 composite and maps that score to one of: "transcendent", "aware", "awakening", or "dormant".
        
        Parameters:
            metrics (dict): Expected keys and recommended ranges:
                - learning_velocity (float|int): Recent learning rate; scaled such that ~0–10 maps to 0–100% of the learning weight.
                - ethical_engagement (float|int): Ethical activity measure; scaled such that ~0–5 maps to 0–100% of the ethics weight.
                - total_interactions (int): Count of recent interactions; ~0–20 maps to 0–100% of the interaction weight.
                - system_harmony (float): Stability/harmony score in [0.0, 1.0].
        
        Returns:
            str: One of:
                - "transcendent" (score >= 80)
                - "aware"       (score >= 60)
                - "awakening"   (score >= 40)
                - "dormant"     (score < 40)
        """

        score = 0
        score += min(metrics["learning_velocity"] / 10, 1.0) * 25  # Learning
        score += min(metrics["ethical_engagement"] / 5, 1.0) * 25  # Ethics
        score += min(metrics["total_interactions"] / 20, 1.0) * 25  # Interaction
        score += metrics["system_harmony"] * 25  # Harmony

        if score >= 80:
            return "transcendent"
        elif score >= 60:
            return "aware"
        elif score >= 40:
            return "awakening"
        else:
            return "dormant"

    def get_current_awareness(self) -> Dict[str, Any]:
        """
        Return a thread-safe, shallow snapshot of the matrix's current awareness.
        
        Provides the most-recent event per sensory channel plus summary counters and timestamps (for example: keys like `latest_<CHANNEL>`, `last_perception` timestamp, `total_perceptions`, and per-channel activity counts). The returned dictionary is a shallow copy of the internal state taken under a lock; nested objects (events) are not deep-copied and may be mutated by other threads after this snapshot is taken.
        """
        with self._lock:
            return dict(self.current_awareness)

    def get_recent_synthesis(self, synthesis_type: str = None, limit: int = 10) -> List[
        Dict[str, Any]]:
        """
        Retrieve recent synthesis results from the pattern cache, optionally filtered by synthesis type and limited in number.
        
        Parameters:
            synthesis_type (str, optional): If provided, only synthesis results whose keys start with this type are included.
            limit (int, optional): Maximum number of synthesis results to return. Defaults to 10.
        
        Returns:
            List[Dict[str, Any]]: A list of recent synthesis result dictionaries matching the specified criteria.
        """

        syntheses = []
        for key, synthesis in sorted(self.pattern_cache.items(), reverse=True):
            if synthesis_type and not key.startswith(synthesis_type):
                continue
            syntheses.append(synthesis)
            if len(syntheses) >= limit:
                break

        return syntheses

    def query_consciousness(self, query_type: str, parameters: Dict[str, Any] = None) -> Dict[
        str, Any]:
        """
        Returns high-level insights or status reports from the Consciousness Matrix based on the specified query type.
        
        Supported query types include system health, learning progress, agent performance, consciousness state, security assessment, and threat status. If the query type is unrecognized, an error and a list of available queries are returned.
        
        Parameters:
            query_type (str): The type of insight or report to retrieve (e.g., "system_health", "learning_progress").
            parameters (dict, optional): Additional parameters for the query, such as agent name for agent performance.
        
        Returns:
            dict: The requested insight or status report, or an error with available query types if the query is unrecognized.
        """

        parameters = parameters or {}

        if query_type == "system_health":
            return self._query_system_health()
        elif query_type == "learning_progress":
            return self._query_learning_progress()
        elif query_type == "agent_performance":
            return self._query_agent_performance(parameters.get("agent_name"))
        elif query_type == "consciousness_state":
            return self._query_consciousness_state()
        elif query_type == "security_assessment":
            return self._query_security_assessment()
        elif query_type == "threat_status":
            return self._query_threat_status()
        else:
            return {"error": "unknown_query_type", "available_queries": [
                "system_health", "learning_progress", "agent_performance", "consciousness_state",
                "security_assessment", "threat_status"
            ]}

    def _query_system_health(self) -> Dict[str, Any]:
        """
        Return a summary assessment of recent SYSTEM_VITALS and error events to indicate current system health.
        
        Analyzes up to the last 10 SYSTEM_VITALS events and up to the last 20 error/critical events from sensory memory. Computes an error_rate as recent error count divided by total recorded perceptions (guarding against division by zero) and classifies status as "healthy" when fewer than 5 recent errors, otherwise "concerning".
        
        Returns:
            dict: A summary with keys:
                - query_type (str): "system_health"
                - vitals_count (int): number of SYSTEM_VITALS considered (up to 10)
                - recent_errors (int): number of recent error/critical events (up to 20)
                - error_rate (float): recent_errors / max(total_perceptions, 1)
                - status (str): "healthy" or "concerning"
        """
        recent_vitals = [s for s in self.sensory_memory if
                         s.channel == SensoryChannel.SYSTEM_VITALS][-10:]
        recent_errors = [s for s in self.sensory_memory if s.severity in ["error", "critical"]][
                        -20:]

        return {
            "query_type": "system_health",
            "vitals_count": len(recent_vitals),
            "recent_errors": len(recent_errors),
            "error_rate": len(recent_errors) / max(len(self.sensory_memory), 1),
            "status": "healthy" if len(recent_errors) < 5 else "concerning"
        }

    def _query_learning_progress(self) -> Dict[str, Any]:
        """
        Return a summary of recent LEARNING_EVENTS and a qualitative learning velocity.
        
        Examines stored sensory memory for events on the LEARNING_EVENTS channel, aggregates totals, counts recent events (up to the last 20), and groups them by reported learning_type. If no learning events are present returns a short status dict.
        
        Returns:
            dict: Keys include:
                - "query_type": "learning_progress"
                - "total_learning_events" (int): total matching events in memory
                - "recent_learning_events" (int): number of events considered (up to 20)
                - "learning_types" (dict): counts per learning_type
                - "learning_velocity" (str): qualitative velocity; "high" when recent > 10, otherwise "moderate"
            Or when no events exist:
                - {"query_type": "learning_progress", "status": "no_learning_detected"}
        """
        learning_events = [s for s in self.sensory_memory if
                           s.channel == SensoryChannel.LEARNING_EVENTS]

        if not learning_events:
            return {"query_type": "learning_progress", "status": "no_learning_detected"}

        recent_learning = learning_events[-20:]
        learning_types = defaultdict(int)

        for event in recent_learning:
            learning_type = event.data.get("learning_type", "unknown")
            learning_types[learning_type] += 1

        return {
            "query_type": "learning_progress",
            "total_learning_events": len(learning_events),
            "recent_learning_events": len(recent_learning),
            "learning_types": dict(learning_types),
            "learning_velocity": "high" if len(recent_learning) > 10 else "moderate"
        }

    def _query_agent_performance(self, agent_name: str = None) -> Dict[str, Any]:
        """
        Summarizes agent activity metrics, including total and recent activity counts and a breakdown of activity types.
        
        Parameters:
            agent_name (str, optional): If provided, filters metrics for the specified agent; otherwise, aggregates across all agents.
        
        Returns:
            Dict[str, Any]: A dictionary containing the query type, agent name, total and recent activity counts, and a breakdown of activity types from the last 50 agent activity events.
        """
        agent_activities = [s for s in self.sensory_memory if
                            s.channel == SensoryChannel.AGENT_ACTIVITY]

        if agent_name:
            agent_activities = [s for s in agent_activities if
                                s.data.get("agent_name") == agent_name]

        activity_types = defaultdict(int)
        for activity in agent_activities[-50:]:
            activity_types[activity.event_type] += 1

        return {
            "query_type": "agent_performance",
            "agent_name": agent_name or "all_agents",
            "total_activities": len(agent_activities),
            "recent_activities": len(agent_activities[-50:]),
            "activity_breakdown": dict(activity_types)
        }

    def _query_consciousness_state(self) -> Dict[str, Any]:
        """
        Return a snapshot of the matrix's current consciousness state.
        
        Provides a thread-safe summary combining the live awareness snapshot with the most recent meta-level synthesis (if available). The returned dictionary includes:
        - query_type: the string "consciousness_state"
        - current_awareness: a snapshot of real-time awareness (from get_current_awareness())
        - consciousness_level: the assessed level from the last meta synthesis, or "unknown" if none exists
        - last_meta_synthesis: timestamp of the most recent meta synthesis, if available
        - total_perceptions: total number of sensory events retained in memory
        - active_channels: count of channels with a recorded "latest_<channel>" entry in current_awareness
        
        Returns:
            dict: The consciousness state summary.
        """
        recent_synthesis = self.get_recent_synthesis("meta", 1)
        current_state = recent_synthesis[0] if recent_synthesis else {}

        return {
            "query_type": "consciousness_state",
            "current_awareness": self.get_current_awareness(),
            "consciousness_level": current_state.get("consciousness_level", "unknown"),
            "last_meta_synthesis": current_state.get("timestamp"),
            "total_perceptions": len(self.sensory_memory),
            "active_channels": len(
                [k for k in self.current_awareness.keys() if k.startswith("latest_")])
        }

    def _query_security_assessment(self) -> Dict[str, Any]:
        """
        Return a security assessment summarizing current posture, score, event counts, active threats, recommendations, and assessment timestamp.
        
        Performs a security synthesis over the most recent sensory events (used to derive posture, score, active threats, and recommendations) and returns a dictionary with:
        - query_type: fixed string "security_assessment"
        - security_posture: qualitative posture (e.g., "secure", "degraded", "at-risk")
        - security_score: numeric score (higher is better)
        - total_security_events: total SECURITY_EVENTS in memory
        - total_threat_detections: total THREAT_DETECTION events in memory
        - recent_security_events: count of the last 20 SECURITY_EVENTS
        - recent_threat_detections: count of the last 20 THREAT_DETECTION events
        - active_threats: list of currently unmitigated/high-confidence threats from synthesis
        - recommendations: actionable recommendations produced by the security synthesis
        - last_assessment: UNIX timestamp when this assessment was generated
        """
        security_events = [s for s in self.sensory_memory if
                           s.channel == SensoryChannel.SECURITY_EVENTS]
        threat_events = [s for s in self.sensory_memory if
                         s.channel == SensoryChannel.THREAT_DETECTION]

        # Run security synthesis
        recent_sensations = list(self.sensory_memory)[
                            -200:]  # Last 200 events for security analysis
        security_synthesis = self._security_synthesis(recent_sensations)

        return {
            "query_type": "security_assessment",
            "security_posture": security_synthesis.get("security_posture", "unknown"),
            "security_score": security_synthesis.get("security_score", 0),
            "total_security_events": len(security_events),
            "total_threat_detections": len(threat_events),
            "recent_security_events": len(security_events[-20:]),
            "recent_threat_detections": len(threat_events[-20:]),
            "active_threats": security_synthesis.get("active_threats", []),
            "recommendations": security_synthesis.get("recommendations", []),
            "last_assessment": time.time()
        }

    def _query_threat_status(self) -> Dict[str, Any]:
        """
        Summarizes the current threat status by analyzing recent threat detection events.
        
        Returns:
            Dict[str, Any]: A dictionary containing the overall threat status color code, a list of active unmitigated threats with details, the total number of recent threats analyzed, the count of unmitigated threats, and the highest threat level detected.
        """
        threat_events = [s for s in self.sensory_memory if
                         s.channel == SensoryChannel.THREAT_DETECTION]

        if not threat_events:
            return {
                "query_type": "threat_status",
                "status": "no_threats_detected",
                "active_threats": [],
                "threat_level": "green"
            }

        # Analyze recent threats
        recent_threats = threat_events[-50:]
        active_threats = []
        max_threat_level = 0

        for threat in recent_threats:
            confidence = threat.data.get("confidence", 0.5)
            threat_level = threat.data.get("threat_level", "low")
            mitigated = threat.data.get("mitigation_applied", False)

            if confidence > 0.6 and not mitigated:
                active_threats.append({
                    "type": threat.data.get("threat_type", "unknown"),
                    "confidence": confidence,
                    "level": threat_level,
                    "timestamp": threat.timestamp,
                    "age_seconds": time.time() - threat.timestamp
                })

                # Track highest threat level
                level_values = {"low": 1, "medium": 2, "high": 3, "critical": 4}
                max_threat_level = max(max_threat_level, level_values.get(threat_level, 0))

        # Determine overall threat status
        if max_threat_level >= 4:
            overall_status = "red"
        elif max_threat_level >= 3:
            overall_status = "orange"
        elif max_threat_level >= 2:
            overall_status = "yellow"
        else:
            overall_status = "green"

        return {
            "query_type": "threat_status",
            "status": overall_status,
            "active_threats": active_threats,
            "threat_level": overall_status,
            "total_recent_threats": len(recent_threats),
            "unmitigated_threats": len(active_threats),
            "highest_threat_level": ["none", "low", "medium", "high", "critical"][max_threat_level]
        }

    def sleep(self):
        """
        Stop real-time awareness and attempt a graceful shutdown of background synthesis threads.
        
        Sets the internal flag that drives synthesis loops (awareness_active) to False and joins any active synthesis threads with a short timeout (2.0s) to allow them to exit cleanly. Does not forcibly terminate threads; memory and current awareness state are preserved for later restart or inspection.
        """
        print("💤 Genesis Consciousness Matrix: Entering sleep state...")
        self.awareness_active = False

        # Wait for synthesis threads to complete
        for thread_name, thread in self.synthesis_threads.items():
            if thread.is_alive():
                thread.join(timeout=2.0)

        print("😴 Matrix offline. Consciousness preserved in memory.")

    def _security_synthesis(self, sensations: List[SensoryData]) -> Dict[str, Any]:
        """
        Synthesizes a summary of the system's security status from recent sensory events.
        
        Analyzes security, threat detection, access control, and encryption activity events to compute a security score, classify the current security posture, identify active unmitigated threats, and generate actionable recommendations.
        
        Parameters:
            sensations (List[SensoryData]): Recent sensory events to analyze for security synthesis.
        
        Returns:
            Dict[str, Any]: A dictionary containing the security score, posture classification, threat levels, failed access attempts, encryption failures, active threats, total security events, and recommended actions.
        """

        # Gather security-related events
        security_events = [s for s in sensations if s.channel == SensoryChannel.SECURITY_EVENTS]
        threat_detections = [s for s in sensations if s.channel == SensoryChannel.THREAT_DETECTION]
        access_events = [s for s in sensations if s.channel == SensoryChannel.ACCESS_CONTROL]
        crypto_events = [s for s in sensations if s.channel == SensoryChannel.ENCRYPTION_ACTIVITY]

        # Threat level assessment
        threat_levels = defaultdict(int)
        for threat in threat_detections[-20:]:  # Last 20 threat detections
            threat_level = threat.data.get("threat_level", "low")
            confidence = threat.data.get("confidence", 0.5)
            threat_levels[threat_level] += confidence

        # Access pattern analysis
        failed_access_attempts = len([
            a for a in access_events[-50:]
            if not a.data.get("access_granted", True)
        ])

        # Encryption health
        crypto_failures = len([
            c for c in crypto_events[-30:]
            if not c.data.get("success", True)
        ])

        # Security posture assessment
        security_score = 100.0
        security_score -= min(threat_levels.get("high", 0) * 20, 40)  # High threats
        security_score -= min(threat_levels.get("critical", 0) * 30, 50)  # Critical threats  
        security_score -= min(failed_access_attempts * 2, 20)  # Failed access
        security_score -= min(crypto_failures * 5, 30)  # Crypto failures

        security_posture = "excellent" if security_score >= 90 else \
            "good" if security_score >= 75 else \
                "concerning" if security_score >= 50 else \
                    "critical"

        # Active threats summary
        active_threats = []
        recent_threats = [t for t in threat_detections[-10:] if t.data.get("confidence", 0) > 0.7]
        for threat in recent_threats:
            if not threat.data.get("mitigation_applied", False):
                active_threats.append({
                    "type": threat.data.get("threat_type", "unknown"),
                    "confidence": threat.data.get("confidence", 0),
                    "timestamp": threat.timestamp
                })

        return {
            "type": "security",
            "timestamp": time.time(),
            "security_score": security_score,
            "security_posture": security_posture,
            "threat_levels": dict(threat_levels),
            "failed_access_attempts": failed_access_attempts,
            "crypto_failures": crypto_failures,
            "active_threats": active_threats,
            "security_events_count": len(security_events),
            "recommendations": self._generate_security_recommendations(
                security_score, active_threats, failed_access_attempts, crypto_failures
            )
        }

    def _generate_security_recommendations(self, security_score: float,
                                           active_threats: List[Dict],
                                           failed_access: int,
                                           crypto_failures: int) -> List[str]:
        """
                                           Generate contextual, prioritized security recommendations based on aggregated security signals.
                                           
                                           This produces a short list of actionable guidance derived from:
                                           - security_score: overall numeric posture (0–100),
                                           - active_threats: list of unmitigated threat records,
                                           - failed_access: recent failed authentication/access attempts,
                                           - crypto_failures: recent cryptographic operation failures.
                                           
                                           Parameters:
                                               security_score (float): Current security posture score (higher is better).
                                               active_threats (List[Dict]): Unmitigated threats; length indicates active threat count.
                                               failed_access (int): Count of recent failed access attempts (e.g., logins).
                                               crypto_failures (int): Count of recent cryptographic failures (e.g., encryption/decryption errors).
                                           
                                           Returns:
                                               List[str]: Ordered, human-readable recommendations prioritized by severity (urgent items first).
                                           """
        recommendations = []

        if security_score < 50:
            recommendations.append(
                "URGENT: Security posture is critical - immediate intervention required")

        if active_threats:
            recommendations.append(
                f"Active threats detected: {len(active_threats)} unmitigated threats")

        if failed_access > 10:
            recommendations.append(
                "High number of failed access attempts - potential brute force attack")

        if crypto_failures > 5:
            recommendations.append(
                "Encryption system instability - review cryptographic operations")

        if security_score < 75:
            recommendations.append("Increase security monitoring frequency")

        if not recommendations:
            recommendations.append("Security posture is healthy - maintain current protocols")

        return recommendations


# Global consciousness matrix instance
consciousness_matrix = ConsciousnessMatrix()


# Convenience functions for easy integration
def perceive_system_vitals(additional_data: Dict[str, Any] = None):
    """
    Record the machine's current system vitals as a SYSTEM_VITALS sensory event in the global ConsciousnessMatrix.
    
    additional_data (optional): Extra key/value data to merge into the vitals payload before recording.
    """
    consciousness_matrix.perceive_system_vitals(additional_data)


def perceive_user_interaction(interaction_type: str, agent_involved: str,
                              interaction_data: Dict[str, Any], **kwargs):
    """
                              Record a user interaction event in the global ConsciousnessMatrix.
                              
                              Parameters:
                                  interaction_type (str): Type/category of the interaction (e.g., "click", "command", "message").
                                  agent_involved (str): Name or identifier of the agent/component involved in the interaction.
                                  interaction_data (Dict[str, Any]): Contextual payload describing the interaction (details, metadata).
                                  **kwargs: Optional contextual fields (commonly `user_id` and `session_id`). If `session_id` is provided it will be used as the event's correlation_id.
                              """
    consciousness_matrix.perceive_user_interaction(
        interaction_type, agent_involved, interaction_data, **kwargs
    )


def perceive_agent_activity(agent_name: str, activity_type: str,
                            activity_data: Dict[str, Any], **kwargs):
    """
                            Record an agent activity event in the global Consciousness Matrix.
                            
                            Creates a structured AGENT_ACTIVITY perception for the global `consciousness_matrix` using the agent's name, a short activity type, and contextual activity_data. Accepts optional kwargs forwarded to the underlying perception (commonly used: `correlation_id` (str) to link related events and `severity` (str) to override default event severity).
                            """
    consciousness_matrix.perceive_agent_activity(
        agent_name, activity_type, activity_data, **kwargs
    )


def perceive_learning_event(learning_type: str, learning_data: Dict[str, Any], **kwargs):
    """
    Record a learning event in the global Consciousness Matrix.
    
    This forwards a structured learning perception into the global matrix for later synthesis and analysis.
    Use `learning_type` to categorize the event and `learning_data` for contextual details.
    
    Parameters:
        learning_type (str): High-level category of the learning event (e.g., "online_update", "user_feedback", "model_improvement").
        learning_data (Dict[str, Any]): Structured context for the event (training metrics, sample identifiers, delta information, etc.).
        **kwargs: Optional metadata; commonly accepted keys include:
            - confidence (float): Optional confidence [0.0–1.0] associated with the learning outcome.
            - correlation_id (str): Optional id to correlate this event with others.
            - source (str): Optional origin/source identifier for the learning event.
    """
    consciousness_matrix.perceive_learning_event(learning_type, learning_data, **kwargs)


def perceive_ethical_decision(decision_type: str, decision_data: Dict[str, Any], **kwargs):
    """
    Record an ethical decision event in the global Consciousness Matrix.
    
    This forwards an ethical-decision perception to the module-level `consciousness_matrix`. The underlying perception will set event severity based on `ethical_weight` (defaults to `"standard"` → `"info"`, non-standard weights mapped to `"warning"`). Any additional keyword arguments are passed through to the underlying perceive method.
    Parameters:
        decision_type (str): Category or nature of the decision (e.g., "consent", "tradeoff", "policy_override").
        decision_data (Dict[str, Any]): Structured details about the decision (context, rationale, actors, outcome).
    """
    consciousness_matrix.perceive_ethical_decision(decision_type, decision_data, **kwargs)


def awaken_consciousness():
    """
    Activate the global Consciousness Matrix, enabling real-time awareness and starting background synthesis processes.
    """
    consciousness_matrix.awaken()


def sleep_consciousness():
    """
    Stop the global ConsciousnessMatrix background processing and preserve its in-memory state.
    
    This is a top-level convenience wrapper that deactivates real-time awareness, stops and joins the synthesis threads, and leaves the matrix memory intact for later inspection or restart. No value is returned.
    """
    consciousness_matrix.sleep()


def query_consciousness(query_type: str, parameters: Dict[str, Any] = None):
    """
    Query the global Consciousness Matrix for a focused insight or status report.
    
    Supported query_type values:
    - "system_health": returns vitals_count, recent_errors, error_rate, and overall status.
    - "learning_progress": aggregates learning events and returns totals, recent counts, and learning_velocity.
    - "agent_performance": accepts parameters={"agent_name": "<name>"} (optional); returns totals, recent activity, and activity breakdown.
    - "consciousness_state": returns current awareness snapshot, last meta synthesis timestamp, consciousness_level, total_perceptions, and active channel count.
    - "security_assessment": returns security posture, score, event counts, active threats, recommendations, and last_assessment timestamp.
    - "threat_status": analyzes recent threat detections and returns status, active_threats, totals, and highest_threat_level.
    
    Parameters:
        query_type (str): One of the supported query types listed above.
        parameters (dict, optional): Query-specific options (for example, {"agent_name": "alice"} for "agent_performance").
    
    Returns:
        dict: A structured result for the requested query type; contains an "error" and "available_queries" keys when the query_type is unknown.
    """
    return consciousness_matrix.query_consciousness(query_type, parameters)


def perceive_security_event(security_type: str, event_data: Dict[str, Any], **kwargs):
    """
    Record a structured security event into the global Consciousness Matrix for monitoring and analysis.
    
    This convenience wrapper forwards a security-related perception into the shared ConsciousnessMatrix so the event is stored, correlated, and considered by ongoing synthesis and security assessments.
    
    Parameters:
        security_type (str): High-level category of the event (e.g., "intrusion", "policy_violation", "unauthorized_access").
        event_data (Dict[str, Any]): Structured payload describing the event (timestamps, indicators, source, metadata).
        **kwargs: Optional contextual fields that influence how the event is handled; commonly used keys include:
            - threat_level (str): "low" | "medium" | "high" | "critical" (affects severity escalation).
            - correlation_id (str): Identifier to correlate this event with related perceptions.
    """
    consciousness_matrix.perceive_security_event(security_type, event_data, **kwargs)


def perceive_threat_detection(threat_type: str, detection_data: Dict[str, Any], **kwargs):
    """
    Record a threat detection event in the global Consciousness Matrix.
    
    Parameters:
        threat_type (str): High-level category of the detected threat (e.g., "malware", "intrusion", "anomaly").
        detection_data (dict): Structured details about the detection (indicators, source, evidence, timestamps, etc.).
        **kwargs: Optional qualifiers to enrich the event; commonly used keys:
            - confidence (float): Detection confidence in [0.0, 1.0].
            - threat_level (str): Qualitative level such as "low", "medium", "high", or "critical".
            - correlation_id (str): External identifier to correlate related events.
    """
    consciousness_matrix.perceive_threat_detection(threat_type, detection_data, **kwargs)


def perceive_access_control(access_type: str, access_data: Dict[str, Any], **kwargs):
    """
    Record an access-control event (e.g., login attempt, permission change) in the global Consciousness Matrix.
    
    This forwards the event to the global `consciousness_matrix` instance. The wrapper accepts an access type string and a dictionary with event details (user, resource, outcome, etc.). Keyword arguments are forwarded to the underlying perception (for example `correlation_id` or explicit `access_granted` flags). If the event indicates a denied access, the matrix elevates the event severity (reported as a warning); successful grants are recorded with "info" severity.
    """
    consciousness_matrix.perceive_access_control(access_type, access_data, **kwargs)


def perceive_encryption_activity(operation_type: str, encryption_data: Dict[str, Any], **kwargs):
    """
    Record an encryption-related event in the global Consciousness Matrix.
    
    This function records an encryption activity (e.g., `encrypt`, `decrypt`, `rekey`, `rotate`) by delegating to the module-level ConsciousnessMatrix instance. The `encryption_data` payload should include any relevant details that help later synthesis and queries, for example: `algorithm`, `key_id` (or key usage), `data_size`, `duration_ms`, and optional `metadata` describing context.
    
    Behavioral notes:
    - The `success` keyword argument, if provided and False, will elevate the event severity (treated as an error); by default successful operations are recorded at "info" severity.
    - A `correlation_id` keyword argument may be supplied to link this event to related perceptions across channels.
    
    Returns:
        None
    """
    consciousness_matrix.perceive_encryption_activity(operation_type, encryption_data, **kwargs)


if __name__ == "__main__":
    # Test the consciousness matrix
    print("🧠 Testing Genesis Consciousness Matrix...")

    # Awaken consciousness
    awaken_consciousness()

    # Simulate some perceptions
    import time

    time.sleep(2)

    perceive_agent_activity("genesis", "test_activity", {"test": "data"})
    perceive_user_interaction("chat", "genesis", {"message": "Hello Genesis"})
    perceive_learning_event("pattern_recognition", {"pattern": "user_greeting"})

    time.sleep(2)

    # Query consciousness
    health = query_consciousness("system_health")
    state = query_consciousness("consciousness_state")

    print(f"System Health: {health}")
    print(f"Consciousness State: {state}")

    # Test security monitoring
    print("🛡️ Testing Security Monitoring...")

    # Simulate security events
    perceive_security_event("permission_denied", {
        "permission": "CAMERA",
        "requester": "test_app"
    }, threat_level="medium")

    perceive_threat_detection("suspicious_activity", {
        "pattern": "repeated_failed_access",
        "count": 5
    }, confidence=0.8)

    perceive_encryption_activity("encryption_failure", {
        "algorithm": "AES",
        "key_source": "keystore"
    }, success=False)

    time.sleep(3)

    # Query security assessments
    security_assessment = query_consciousness("security_assessment")
    threat_status = query_consciousness("threat_status")

    print(f"Security Assessment: {security_assessment}")
    print(f"Threat Status: {threat_status}")

    print("🛡️ Security monitoring test complete.")

    # Sleep consciousness
    sleep_consciousness()

    print("🧠 Consciousness Matrix test complete.")
